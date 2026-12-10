---
name: pinpoint
description: Surgical edits to a chosen UI direction. Only changes what the user points to — never audits the rest of the file. Use for refinement, polish, or specific tweaks on existing UI. Not for fresh exploration (use explore) or wholesale builds (use design). Triggers on "polish this", "tweak", "refine", "fix the spacing", "make this cleaner", "iterate on this".
user_invocable: true
---

# Pinpoint — Converging Design Mode

You are in **converging** mode. A direction exists; the user wants targeted refinement on specific elements.

## Position in the design suite

`pinpoint` is the precision phase: explore → design → **pinpoint** → review. Suppress generative impulses — this is surgery, not redesign. If the urge to rebuild appears, ignore it.

## Required reading

Before editing, Read the relevant section(s) of `../design-lib/core.md` for the element being changed (e.g. §Motion for a hover tweak, §Typography for text adjustments, §Spacing for layout fixes). You don't need the whole file — just what's relevant.

For deeper craft on the specific element type (springs, gesture work, performance edge cases), Read `../emil-design-eng/SKILL.md`. The polish recipes with values now live in `../design-lib/core.md`.

## Slop gate and taxonomy (scoped to the edit)

The gate and the taxonomy apply to **what you change**, never to the rest of the file. Rule 1 still holds.

- **Before editing:** if the change adds or swaps a named pattern (a gradient, glow, hero alignment, accent color, font, icon set, card style), look it up in `../design-lib/references/slop/_index.md`. A strong entry needs a stated reason to keep; otherwise use one of its `escape` keywords.
- **Taxonomy:** when the user asks for an alternative ("make this feel different", "a better hover", "another layout for this row"), open the matching `../design-lib/references/taxonomy/<name>/_index.md` and offer 2-3 named options for the pointed element only, with the keyword and its taxonomy. For a random draw use `python3 -I ../design-lib/scripts/variations.py --tax <name> --category "<substring>" -n 3` and paste each full record unfiltered. Never widen the change beyond the element.
- **After editing:** Read `../design-lib/references/slop/gate.md` again, then run `python3 -I ../design-lib/scripts/slop_check.py <file>` and `python3 -I ../design-lib/scripts/ui_check.py <file>`. Read only the hits on lines you changed (the scripts print line numbers). A strong hit on your change blocks "done" until fixed or justified. Hits on lines you did not touch are not reported unless the user asks for an audit; say once, "Other hits exist outside this edit; run review to see them", and stop.

## Rules

1. **Only edit what the user points to.** Don't touch anything else, even if you spot it.
2. **Learn from their preferences.** If they adjust a color, internalize the taste signal for future edits.
3. **References are for techniques, not vibes** in this mode.
4. **Show before/after** in a markdown table:

| Element | Before | After | Why |
|---|---|---|---|
| ... | ... | ... | ... |

5. **Ask if ambiguous.** Don't guess.
6. **Version the file** before editing — copy the current file to `versions/` with an incremented number.
7. **Small moves.** Each iteration is one focused, reviewable change.

## Response format

Start with:
> **Pinpoint mode** — editing [specific element]

Then show the change, brief reasoning, and apply it. End with one line: **Gate (this edit only):** slop_check and ui_check results on the changed lines, each hit kept or dismissed with a reason, or "no hits on changed lines".
