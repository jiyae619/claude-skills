#!/usr/bin/env python3
"""Stop hook: block "done" until the slop gate has run after the last front-end edit.

Reads the hook JSON on stdin (needs `transcript_path`, `session_id`). It blocks only when,
in this session, the `design` skill was used (Skill tool, /design, or a Read of
design-lib/core.md) AND a front-end file (html, css, jsx, tsx,
vue, svelte) was written or edited AND slop_check.py or ui_check.py has not run since that last edit.
Everything else passes silently. After MAX_BLOCKS blocks in one session it lets the turn
finish, so a broken check can never trap the session in a loop.

Install (user settings, all projects):
  "hooks": {"Stop": [{"hooks": [{"type": "command",
      "command": "python3 -I <path>/design-lib/scripts/gate_hook.py"}]}]}
"""
import json
import os
import sys
import tempfile

FRONTEND = ('.html', '.htm', '.css', '.jsx', '.tsx', '.vue', '.svelte')
EDIT_TOOLS = {'Write', 'Edit', 'MultiEdit'}
MAX_BLOCKS = 3


def tool_uses(path):
    """Yield (index, name, input) for every tool_use in the transcript, in order."""
    i = 0
    with open(path, encoding='utf-8', errors='replace') as fh:
        for line in fh:
            try:
                o = json.loads(line)
            except ValueError:
                continue
            msg = o.get('message')
            content = msg.get('content') if isinstance(msg, dict) else None
            if not isinstance(content, list):
                continue
            for b in content:
                if isinstance(b, dict) and b.get('type') == 'tool_use':
                    i += 1
                    yield i, b.get('name', ''), b.get('input') or {}


def typed_design(path):
    """True if the user invoked /design directly (command tag in a user message)."""
    with open(path, encoding='utf-8', errors='replace') as fh:
        return any('<command-name>/design</command-name>' in l or
                   '<command-name>design</command-name>' in l for l in fh)


def main():
    try:
        data = json.load(sys.stdin)
        path = data['transcript_path']
        sid = str(data.get('session_id', 'unknown'))
    except (ValueError, KeyError):
        return
    if not os.path.exists(path):
        return

    design_used = typed_design(path)
    last_edit = 0
    last_check = 0
    last_ui = 0
    for i, name, inp in tool_uses(path):
        if name == 'Skill' and str(inp.get('skill', '')).split(':')[-1] == 'design':
            design_used = True
        if name == 'Read' and 'design-lib/core.md' in str(inp.get('file_path', '')):
            design_used = True
        if name in EDIT_TOOLS and str(inp.get('file_path', '')).lower().endswith(FRONTEND):
            last_edit = i
        if name == 'Bash' and 'slop_check.py' in str(inp.get('command', '')):
            last_check = i
        if name == 'Bash' and 'ui_check.py' in str(inp.get('command', '')):
            last_ui = i
    if not (design_used and last_edit and (last_check < last_edit or last_ui < last_edit)):
        return
    missing = [n for n, v in (('slop_check.py', last_check), ('ui_check.py', last_ui)) if v < last_edit]

    counter = os.path.join(tempfile.gettempdir(), f'slop-gate-blocks-{sid}')
    try:
        n = int(open(counter).read())
    except (OSError, ValueError):
        n = 0
    if n >= MAX_BLOCKS:
        return
    open(counter, 'w').write(str(n + 1))
    reason = ('DESIGN CHECKS NOT RUN. You built or edited a front-end file in a design session '
              'and ' + ' and '.join(missing) + ' has not run since the last edit. Read '
              'design-lib/references/slop/gate.md again, run '
              '`python3 -I <design-lib>/scripts/slop_check.py <files>` and `ui_check.py <files>`, '
              'run ui_probe.js on the rendered page, handle each hit, judge the judgment entries '
              'by eye, and put a "Slop gate" line and a "UI check" line in your final message. '
              'Do not finish before that.')
    print(json.dumps({'decision': 'block', 'reason': reason}))


if __name__ == '__main__':
    main()
