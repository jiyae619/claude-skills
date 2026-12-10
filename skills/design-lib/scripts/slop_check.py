#!/usr/bin/env python3
"""Run the slop registry's regex signals against built files.

Usage: python3 -I slop_check.py FILE [FILE ...]

Reads every entry in ../references/slop/P*.md. For entries whose detect kind is
`code` or `hybrid`, it searches each file with the entry's `signals` regexes and
reports hits. `code` hits are decisive; `hybrid` hits are candidates a reader must
confirm. `judgment` entries have no regex: they are listed at the end for the
model to judge against the screenshot and copy. Exit status 1 if any strong
entry has a hit, else 0.
"""
import glob
import os
import re
import sys

SLOP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'references', 'slop')


def split_top_level(s):
    """Split a signals string on ', ' that sits outside [], {} and ()."""
    parts, depth, cur, i = [], 0, '', 0
    while i < len(s):
        c = s[i]
        if c == '\\' and i + 1 < len(s):
            cur += s[i:i + 2]
            i += 2
            continue
        if c in '[{(':
            depth += 1
        elif c in ']})':
            depth = max(0, depth - 1)
        if depth == 0 and s.startswith(', ', i):
            parts.append(cur)
            cur = ''
            i += 2
            continue
        cur += c
        i += 1
    parts.append(cur)
    return [p for p in parts if p]


def load_entries():
    entries = []
    for f in sorted(glob.glob(os.path.join(SLOP, 'P*.md'))):
        text = open(f, encoding='utf-8').read()
        for block in re.split(r'(?m)^(?=#### )', text)[1:]:
            head = block.split('\n', 1)[0]
            m = re.match(r'#### (.*?)(?: \([^)]*\))?\s+`([^`]+)`', head)
            name = m.group(1).strip() if m else head[5:].strip()
            fields = dict(re.findall(r'(?m)^- (\w+): (.*)$', block))
            detect = fields.get('detect', '')
            kind = re.search(r'kind=(\w+)', detect)
            kind = kind.group(1) if kind else 'judgment'
            sig = []
            sm = re.search(r'signals=(.*?)(?:; note=|$)', detect)
            if sm:
                sig = split_top_level(sm.group(1).strip())
            entries.append({'name': name, 'kind': kind, 'signals': sig,
                            'severity': fields.get('severity', 'weak'),
                            'tell': fields.get('tell', ''),
                            'escape': fields.get('escape', ''),
                            'part': os.path.basename(f)})
    return entries


def main(paths):
    entries = load_entries()
    if not paths:
        sys.exit(__doc__)
    texts = {p: open(p, encoding='utf-8', errors='replace').read() for p in paths}
    strong_hit = False
    bad_patterns = []
    print(f'{len(entries)} entries loaded: '
          f"{sum(e['kind'] == 'code' for e in entries)} code, "
          f"{sum(e['kind'] == 'hybrid' for e in entries)} hybrid, "
          f"{sum(e['kind'] == 'judgment' for e in entries)} judgment\n")
    hits = []
    for e in entries:
        if e['kind'] == 'judgment':
            continue
        variants = []
        for pat in e['signals']:
            variants.append(pat)
            # Registry signals are often written for JSX (fontStyle); also try CSS (font-style).
            kebab = re.sub(r'(?<=[a-z])([A-Z])(?=[a-z])', lambda m: '-' + m.group(1).lower(), pat)
            if kebab != pat:
                variants.append(kebab)
        for pat in variants:
            try:
                rx = re.compile(pat)
            except re.error:
                bad_patterns.append((e['name'], pat))
                continue
            if rx.search(''):
                bad_patterns.append((e['name'], pat + '  (matches empty string, skipped)'))
                continue
            for p, t in texts.items():
                for m in rx.finditer(t):
                    line = t.count('\n', 0, m.start()) + 1
                    hits.append((e, p, line, m.group(0)[:60]))
    seen = set()
    for sev in ('strong', 'weak'):
        for e, p, line, snip in hits:
            if e['severity'] != sev:
                continue
            key = (e['name'], p, line)
            if key in seen:
                continue
            seen.add(key)
            tag = 'DECISIVE' if e['kind'] == 'code' else 'confirm'
            print(f"[{sev.upper()}][{tag}] {e['name']}  {os.path.basename(p)}:{line}  {snip!r}")
            if sev == 'strong':
                strong_hit = True
    if not hits:
        print('No regex hits.')
    names = {h[0]['name'] for h in hits}
    if names:
        print('\nEscapes for the entries that hit:')
        for e in entries:
            if e['name'] in names and e['escape']:
                print(f"  {e['name']} -> {e['escape']}")
    print('\nJudgment entries (no regex; read the screenshot and copy):')
    for e in entries:
        if e['kind'] == 'judgment':
            print(f"  [{e['severity']}] {e['name']}: {e['tell'][:110]}")
    if bad_patterns:
        print('\nSignals that failed to compile in Python (check the registry):')
        for n, pat in bad_patterns:
            print(f'  {n}: {pat}')
    sys.exit(1 if strong_hit else 0)


if __name__ == '__main__':
    main(sys.argv[1:])
