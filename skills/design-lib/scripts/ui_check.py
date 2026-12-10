#!/usr/bin/env python3
"""Static check of built HTML/CSS/JSX files against the design-lib core rules.

Usage: python3 -I ui_check.py FILE [FILE ...]

Complements slop_check.py (taste) with mechanical rules from core.md: motion, accessibility,
typography, copy. Prints FAIL (a rule is broken) and WARN (a likely problem to read) lines as
file:line. Exit status 1 if any FAIL. Rendered measurements (hit area, contrast, overflow,
accessible names) cannot be done on source: run ui_probe.js in the browser for those.
"""
import re
import sys

HOVER_MEDIA = re.compile(r'@media[^{]*hover:\s*hover[^{]*\{')


def line_of(text, pos):
    return text.count('\n', 0, pos) + 1


def media_ranges(text):
    """Character ranges of @media (hover: hover) blocks, by brace matching."""
    out = []
    for m in HOVER_MEDIA.finditer(text):
        depth, i = 1, m.end()
        while i < len(text) and depth:
            depth += {'{': 1, '}': -1}.get(text[i], 0)
            i += 1
        out.append((m.start(), i))
    return out


def durations(decl):
    for num, unit in re.findall(r'(?<![\w.-])(\d*\.?\d+)(ms|s)\b', decl):
        yield float(num) * (1000 if unit == 's' else 1)


def check(path):
    t = open(path, encoding='utf-8', errors='replace').read()
    res = []
    add = lambda sev, pos, msg: res.append((sev, line_of(t, pos), msg))
    is_markup = bool(re.search(r'<html|<body|<div|<main|<section|return\s*\(', t, re.I))

    for m in re.finditer(r'transition(?:-property)?\s*:\s*all\b', t):
        add('FAIL', m.start(), 'transition: all. Name the properties.')
    for m in re.finditer(r'(?:transition|animation)[^;{}]*\bease-in\b(?!-)', t):
        add('FAIL', m.start(), 'ease-in on UI motion. Use the --ease-out token.')
    for m in re.finditer(r'(?:transition|animation)(?:-duration)?\s*:[^;{}]*', t):
        if any(d > 300 for d in durations(m.group(0))) and 'infinite' not in m.group(0):
            add('WARN', m.start(), 'motion over 300ms. Core: everything under 300ms (hold-to-confirm excepted).')
    for m in re.finditer(r'scale\(\s*0\s*[,)]', t):
        add('FAIL', m.start(), 'scale(0) entry. Start from scale(0.95) with opacity 0.')
    for m in re.finditer(r'will-change\s*:\s*all', t):
        add('FAIL', m.start(), 'will-change: all.')
    for m in re.finditer(r'scale\(\s*0?\.(?:[0-8]\d*|9[0-4]\d*)\s*\)', t):
        if re.search(r':active', t[max(0, m.start() - 160):m.start()]):
            add('WARN', m.start(), 'press scale below 0.95. Core: 0.97, range 0.95-0.98.')

    uses_motion = bool(re.search(r'\b(?:transition|animation)\b\s*:|@keyframes|transition-property', t))
    if uses_motion and not re.search(r'prefers-reduced-motion', t):
        add('FAIL', 0, 'motion present but no prefers-reduced-motion handling.')
    if re.search(r'outline\s*:\s*(?:none|0)\b', t) and not re.search(r':focus-visible', t):
        add('FAIL', 0, 'outline removed with no :focus-visible replacement.')
    if is_markup and re.search(r'<button|<a\s|<input|<select|<textarea', t, re.I) and not re.search(r':focus-visible|:focus\b', t):
        add('WARN', 0, 'interactive elements but no :focus-visible style (browser default may be all you have).')

    ranges = media_ranges(t)
    for m in re.finditer(r':hover\b', t):
        if not any(a <= m.start() < b for a, b in ranges):
            add('WARN', m.start(), ':hover outside @media (hover: hover). Gate hover effects.')

    if re.search(r'transition|animation', t) and not re.search(r'cubic-bezier|--ease', t):
        add('WARN', 0, 'motion without custom easing tokens. Core defines --ease-out, --ease-in-out, --ease-drawer.')

    if is_markup:
        if re.search(r'<html\b', t, re.I) and not re.search(r'<html[^>]*\blang=', t, re.I):
            add('FAIL', 0, '<html> without lang.')
        if re.search(r'<html\b', t, re.I) and not re.search(r'name=["\']viewport', t):
            add('FAIL', 0, 'no meta viewport.')
        if re.search(r'user-scalable\s*=\s*(?:no|0)|maximum-scale\s*=\s*1(?:\.0)?\b', t):
            add('FAIL', 0, 'viewport blocks zoom.')
        for m in re.finditer(r'<img\b(?![^>]*\balt=)[^>]*>', t, re.I):
            add('FAIL', m.start(), '<img> without alt.')
        for m in re.finditer(r'<(?:div|span)\b[^>]*\bon[cC]lick', t):
            add('WARN', m.start(), 'click handler on a div/span. Use a <button> or <a>.')
        ids = set(re.findall(r'<label[^>]*\bfor=["\']([^"\']+)', t))
        for m in re.finditer(r'<(?:input|select|textarea)\b[^>]*>', t, re.I):
            tag = m.group(0)
            if re.search(r'type=["\'](?:hidden|submit|button)', tag):
                continue
            iid = re.search(r'\bid=["\']([^"\']+)', tag)
            if not (iid and iid.group(1) in ids) and not re.search(r'aria-label', tag):
                add('WARN', m.start(), 'form control without a <label for> or aria-label.')
        prev = 0
        for m in re.finditer(r'<h([1-6])\b', t, re.I):
            lvl = int(m.group(1))
            if prev and lvl > prev + 1:
                add('WARN', m.start(), f'heading jumps from h{prev} to h{lvl}.')
            prev = lvl
        if not re.search(r'-webkit-font-smoothing\s*:\s*antialiased', t):
            add('WARN', 0, 'no -webkit-font-smoothing: antialiased on the root.')
        if not re.search(r'text-wrap\s*:\s*(?:balance|pretty)', t):
            add('WARN', 0, 'no text-wrap: balance/pretty on headings or body.')
        if re.search(r'\d', t) and re.search(r'<td|<table', t) and not re.search(r'tabular-nums', t):
            add('WARN', 0, 'tables with numbers but no font-variant-numeric: tabular-nums.')
    for m in re.finditer(r'font-size\s*:\s*(?:1[01]|[0-9])px', t):
        add('WARN', m.start(), 'font size under 12px.')
    for m in re.finditer(r'\$\{[^}]+\}\s+[a-z]+s\b', t):
        window = t[max(0, m.start() - 60):m.end() + 60]
        if not re.search(r'===?\s*1\b|==\s*1\b|plural', window):
            add('WARN', m.start(), 'count followed by a plural noun with no ===1 branch ("1 items").')
    return res


def main(paths):
    if not paths:
        sys.exit(__doc__)
    fail = False
    for p in paths:
        rows = check(p)
        name = p.rsplit('/', 1)[-1]
        for sev, line, msg in sorted(rows, key=lambda r: (r[0] != 'FAIL', r[1])):
            print(f'[{sev}] {name}:{line}  {msg}')
            fail |= sev == 'FAIL'
        if not rows:
            print(f'{name}: no findings')
    print('\nNot checked here (needs a rendered page): hit area 40px, contrast, overflow, accessible names.'
          '\nRun scripts/ui_probe.js in the browser.')
    sys.exit(1 if fail else 0)


if __name__ == '__main__':
    main(sys.argv[1:])
