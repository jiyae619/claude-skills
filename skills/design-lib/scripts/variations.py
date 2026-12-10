#!/usr/bin/env python3
"""Draw random candidates from the taxonomy indexes, minus anything the slop registry bans.

Usage:
  python3 -I variations.py --tax design --category "Hero Composition" -n 3
  python3 -I variations.py --tax layout --category "Page Archetypes" -n 3 --seed 7
  python3 -I variations.py --tax design --list-categories

The random draw is deliberate: asked to "be creative", a model repeats its usual picks.
Candidates whose name matches a strong slop entry are removed (weak ones are kept but
flagged). Each candidate is printed with its record from the taxonomy Part file.
Taxonomies: design, ux, visual, layout, typography.
"""
import argparse
import glob
import os
import random
import re

REF = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'references')


def read_index(tax):
    rows = []
    for line in open(os.path.join(REF, 'taxonomy', tax, '_index.md'), encoding='utf-8'):
        if not line.startswith('- '):
            continue
        parts = [p.strip() for p in line[2:].rstrip('\n').split(' | ')]
        rows.append({'name': parts[0], 'category': parts[-1], 'alias': parts[1] if len(parts) > 2 else ''})
    return rows


def slop_names():
    out = {}
    for line in open(os.path.join(REF, 'slop', '_index.md'), encoding='utf-8'):
        if line.startswith('- '):
            p = [x.strip() for x in line[2:].split(' | ')]
            out[p[0].lower()] = p[2] if len(p) > 2 else 'weak'
    return out


def record(tax, name):
    for f in sorted(glob.glob(os.path.join(REF, 'taxonomy', tax, 'P*.md'))):
        t = open(f, encoding='utf-8').read()
        m = re.search(r'(?m)^#### ' + re.escape(name) + r'(?: \((?:[^()]|\([^()]*\))*\))?(?:[ \t]+`[^`]+`)?[ \t]*\n((?:- .*\n?)+)', t)
        if m:
            return m.group(1).strip()
    return ''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--tax', required=True, choices=['design', 'ux', 'visual', 'layout', 'typography'])
    ap.add_argument('--category', default='')
    ap.add_argument('-n', type=int, default=3)
    ap.add_argument('--seed', type=int)
    ap.add_argument('--list-categories', action='store_true')
    a = ap.parse_args()

    rows = read_index(a.tax)
    if a.list_categories:
        cats = sorted({r['category'] for r in rows})
        print('\n'.join(cats))
        return
    pool = [r for r in rows if a.category.lower() in r['category'].lower()]
    if not pool:
        raise SystemExit(f'No entries match category {a.category!r}. Use --list-categories.')
    slop = slop_names()
    banned = [r for r in pool if slop.get(r['name'].lower()) == 'strong']
    keep = [r for r in pool if slop.get(r['name'].lower()) != 'strong']
    rnd = random.Random(a.seed)
    pick = rnd.sample(keep, min(a.n, len(keep)))
    print(f"{len(pool)} in category, {len(banned)} removed as strong slop, drawing {len(pick)}"
          + (f" (seed {a.seed})" if a.seed is not None else ''))
    if banned:
        print('Removed: ' + ', '.join(r['name'] for r in banned))
    for r in pick:
        flag = '  [weak slop entry: justify or swap]' if r['name'].lower() in slop else ''
        print(f"\n## {r['name']}{flag}\n{r['category']}")
        rec = record(a.tax, r['name'])
        if rec:
            print(rec[:600])


if __name__ == '__main__':
    main()
