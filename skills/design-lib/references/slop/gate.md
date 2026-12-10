# Slop gate

The single registry of what to avoid. It is the AI Slop Taxonomy (Vibe Design Lab, v0.1): 62 entries across 8 Parts. No other file in the suite keeps its own anti-slop list. Run this gate before a build (on the brief) and after a build (on the output). Read this file at both moments: the second read is the point where steps get skipped when they are done from memory.

## What an entry holds

Each entry in `P1` to `P8` has: `detect` (kind, regex `signals`, a `note` on how to judge), `description`, `tell`, `whyDisliked`, `severity`, `cause`, optional `escape` (keywords that replace it, each with the taxonomy it lives in, e.g. `Asymmetric Balance (layout)`), optional `aliases`, and `source`.

| Field | Values | Meaning |
|---|---|---|
| severity | `strong` (21), `weak` (41) | Strong: needs a stated reason to keep. Weak: advisory. |
| detect.kind | `code` (17), `hybrid` (24), `judgment` (21) | Code: regex decides. Hybrid: regex finds candidates, a reader confirms. Judgment: a model decides against the screenshot or copy. |
| cause | `median` (39), `no-constraint` (13), `no-verify` (5), `underspec` (5) | The root cause (Part 8 explains each). Fix the cause, not only the symptom. |

## Procedure

**Before building** (on the brief: movement, hero, layout, type, color, copy plan)

1. Look up each pick in the index (`_index.md`): does a slop entry name it? Open that Part file and read the entry.
2. Strong hit: keep it only with a stated reason (the project's `DESIGN.md` can be that reason). Otherwise swap it.
3. Swaps come only from the entry's own `escape` list. Each escape names a keyword and the taxonomy to open for the full record, so the replacement is a real, named pattern and not an improvised one.
4. Weak hit: note it as an advisory and move on.

**After building** (on the files and the screenshot)

1. **Code and hybrid entries:** run `python3 -I ../../scripts/slop_check.py <built files>` (path from this folder; from a mode it is `../design-lib/scripts/slop_check.py`). It runs every entry's `signals` (JSX property names are also tried in CSS form), marks `code` hits DECISIVE and `hybrid` hits `confirm`, prints each hit's escapes, lists the judgment entries, and exits 1 on a strong hit. Read each `confirm` hit and keep only real ones. Do not substitute your own greps: a hand-picked list misses entries.
2. **Judgment entries:** read the screenshot and the copy against each entry's `tell` and `note`. State which of them you decided by eye.
3. Report: strong findings first, then weak as advisories. Strong findings block "done" until fixed or justified.

## Calibrations to keep

These notes ship with the entries and are not bans:

- **Mesh/Aurora Background Default** was downgraded by the source and is judged only together with **Everywhere Glow**.
- **Lucide-Only Icons**: using Lucide is not the tell. Zero custom icons plus decorative overuse is.
- The slop list outranks the Design Taxonomy's own recipes: a recipe such as Inter plus Bento plus Hero is a starting point that must pass this gate, and the recipe itself trips three entries.
- Copy entries (Vague Aspirational Headline, Korean AI Translationese) have no escape list: read the copy against the `tell`.
- **Part 8 (root causes)** is judgment-only and explains why surface entries appear. Use it to choose the remedy: no constraint means add tokens and a brief, no verify means add the after-build pass, underspec means replace taste words with named keywords.

## Files

`_index.md` lists all 62 entries with severity and Part. `P1` color and surface, `P2` typography, `P3` layout and structure, `P4` components and UI kit, `P5` illustration and imagery, `P6` copy and UX writing, `P7` motion and interaction, `P8` meta and root causes.
