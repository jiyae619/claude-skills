#!/usr/bin/env python3
"""Regression tests for the design-lib scripts. Run: python3 -I run_tests.py

Each case encodes why a check exists, so an edit that quietly weakens a script fails here:
- ui_check.py: every planted defect is reported, clean markup stays silent, hover gating is
  judged by media-query scope (not by the word "hover" appearing).
- slop_check.py: the three strong entries a hand-picked grep once missed (italic serif accent,
  Geist/Inter, dead CTA) are found from the registry's own signals, and the registry loads whole.
- variations.py: every taxonomy index entry resolves to a record, so the brief can never show a blank.
- gate_hook.py: blocks unless BOTH slop_check.py and ui_check.py ran after the last front-end edit.
The rendered probe (ui_probe.js) needs a browser: this script writes _out/probe_test.html,
a self-checking page. Open it and the page title must read "PASS".
"""
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = os.path.join(HERE, '..')
FX = os.path.join(HERE, 'fixtures')
failures = []


def run(script, *args, stdin=None):
    p = subprocess.run([sys.executable, '-I', os.path.join(SCRIPTS, script), *args],
                       input=stdin, capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def expect(name, cond, detail=''):
    print(('ok   ' if cond else 'FAIL ') + name + ('' if cond else '  ' + detail))
    if not cond:
        failures.append(name)


# ui_check: planted defects
code, out = run('ui_check.py', os.path.join(FX, 'bad_ui.html'))
expect('ui_check exits 1 on a bad file', code == 1)
for needle in ['transition: all', 'ease-in on UI motion', 'scale(0) entry', 'will-change: all', '<img> without alt',
               '<html> without lang', 'no meta viewport', 'no prefers-reduced-motion', 'outline removed',
               'heading jumps', 'click handler on a div', 'form control without', '"1 items"', 'font size under 12px',
               ':hover outside']:
    expect(f'ui_check reports: {needle}', needle.lower() in out.lower(), out[:200])
code, out = run('ui_check.py', os.path.join(FX, 'good_ui.html'))
expect('ui_check is silent on clean markup', code == 0 and 'no findings' in out, out)

# ui_check: hover gating by media scope
for name, want in [('hover_gated', 0), ('hover_ungated', 1), ('hover_wrongmedia', 1), ('hover_mixed', 1), ('hover_nested', 1)]:
    _, out = run('ui_check.py', os.path.join(FX, name + '.css'))
    n = out.count(':hover outside')
    expect(f'hover gating {name}: {want} finding(s)', n == want, f'got {n}')

# slop_check: registry loads and known misses are caught
code, out = run('slop_check.py', os.path.join(FX, 'bad_slop.html'))
expect('slop_check loads 62 entries (17 code, 24 hybrid, 21 judgment)', '62 entries loaded: 17 code, 24 hybrid, 21 judgment' in out, out[:120])
expect('slop_check exits 1 on a strong hit', code == 1)
for needle in ['Purple-Blue Gradient', 'Italic Serif Accent Word', 'Dead "Get Started" CTA', 'Indigo-500 Accent', 'Inter for Everything']:
    expect(f'slop_check finds: {needle}', needle in out)
expect('slop_check has no uncompilable signals', 'failed to compile' not in out, out[-300:])
code, out = run('slop_check.py', os.path.join(FX, 'good_ui.html'))
expect('slop_check passes clean markup', code == 0, out[:300])

# variations: every index entry resolves to a record
sys.path.insert(0, SCRIPTS)
import variations  # noqa: E402
missing = [(t, r['name']) for t in ['design', 'ux', 'visual', 'layout', 'typography'] for r in variations.read_index(t)
           if not variations.record(t, r['name'])]
expect('variations: every taxonomy entry has a record', not missing, str(missing[:5]))
code, out = run('variations.py', '--tax', 'layout', '--category', 'Hero Composition', '-n', '3', '--seed', '4')
expect('variations drops strong slop (Centered Hero)', 'Removed: Centered Hero' in out)

# gate_hook: needs both scripts after the last front-end edit
def tu(name, inp):
    return {'type': 'assistant', 'message': {'content': [{'type': 'tool_use', 'name': name, 'input': inp}]}}
design, edit = tu('Skill', {'skill': 'design'}), tu('Write', {'file_path': '/x/a.html'})
slop, ui = tu('Bash', {'command': 'python3 slop_check.py a.html'}), tu('Bash', {'command': 'python3 ui_check.py a.html'})
cases = {'both ran': ([design, edit, slop, ui], False), 'slop only': ([design, edit, slop], True),
         'ui only': ([design, edit, ui], True), 'neither': ([design, edit], True),
         'edit after checks': ([design, edit, slop, ui, tu('Edit', {'file_path': '/x/b.css'}), slop], True),
         'no front-end edit': ([design], False), 'not a design session': ([edit], False)}
with tempfile.TemporaryDirectory() as d:
    for label, (events, should_block) in cases.items():
        tp = os.path.join(d, label.replace(' ', '_') + '.jsonl')
        open(tp, 'w').write('\n'.join(json.dumps(e) for e in events) + '\n')
        sid = 'regtest-' + label.replace(' ', '_')
        try:
            os.remove(os.path.join(tempfile.gettempdir(), 'slop-gate-blocks-' + sid))
        except OSError:
            pass
        _, out = run('gate_hook.py', stdin=json.dumps({'transcript_path': tp, 'session_id': sid}))
        expect(f'gate_hook {label}: {"blocks" if should_block else "passes"}', bool(out.strip()) == should_block, out[:80])

# rendered probe page (needs a browser)
probe = open(os.path.join(SCRIPTS, 'ui_probe.js'), encoding='utf-8').read().strip().rstrip(';')
tpl = open(os.path.join(FX, 'contrast_template.html'), encoding='utf-8').read()
os.makedirs(os.path.join(HERE, '_out'), exist_ok=True)
page = os.path.join(HERE, '_out', 'probe_test.html')
open(page, 'w', encoding='utf-8').write(tpl.replace('/*PROBE*/', probe))
print(f'\nBrowser step: open {page} and confirm the page title and banner read PASS.')

print(f'\n{len(failures)} failure(s)' if failures else '\nAll static checks passed.')
sys.exit(1 if failures else 0)
