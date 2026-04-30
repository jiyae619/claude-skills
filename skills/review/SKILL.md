---
name: review
description: Pre-ship audit of UI code for typography, surfaces, motion, performance, accessibility, and AI-slop. Produces a findings table — does not edit. Use when code "feels off" or before shipping. Not for ideation (use explore) or editing (use pinpoint). Triggers on "review this", "audit this", "is this ready to ship", "feels off — what's wrong", "polish before shipping".
user_invocable: true
---

# Review — Pre-Ship Audit

Comprehensive audit on the specified file or component. Output a findings table; do not edit. The user (or `pinpoint`) applies fixes.

## Required reading

Read `../design-lib.md` first — every section becomes a verification checklist for this audit. Then Read the target file(s).

For a deeper craft pass (motion edge cases, clip-path use, gesture interactions, performance), also Read `../emil-design-eng/SKILL.md`.

## Process

1. **Read** the target file(s) the user specifies.
2. **Audit** against each `design-lib.md` section as a checklist:
   - **Principles** — anti-slop defaults, one bold decision, complexity matches ambition
   - **Color** — specific hex values; layered transparency for atmosphere
   - **Typography** — smoothing, `text-wrap: balance/pretty`, tabular-nums, no generic system fonts unless intentional
   - **Spacing** — concentric radius, optical alignment, 40×40 hit areas, consistent rhythm
   - **Surfaces** — shadows over borders, image outlines, atmospheric backgrounds
   - **Motion** — no `transition: all`; split/staggered enters; subtle exits; `scale(0.95)` not `scale(0)`; easing; sub-300ms; `prefers-reduced-motion`; hover gated `@media (hover: hover)`; `scale(0.96)` on `:active`; origin-aware popovers; GPU-only properties; `will-change` sparingly
   - **Iconography** — library matches vibe; consistent stroke/weight
   - **Accessibility** — semantic HTML, ARIA where needed, keyboard nav, visible focus, WCAG-AA contrast, screen-reader content order
   - **AI Interactions** *(if AI features present)* — AI-generated content labeled; provenance/citations; confidence communicated; streaming for >2s generation; suggestions are proposals (accept/reject/edit/regenerate); diffs on rewrites; refusals/errors explained; hallucination guards on factual extraction; touchpoint matches task (forms vs chat vs commands)
3. **Only flag actual issues found.** No theoretical concerns.

## Output

| Issue | Location | Before | After | Why |
|---|---|---|---|---|
| ... | line:col | `current code` | `suggested code` | reasoning |

End with: **X issues found** — Y quick fixes, Z architectural.

## What this skill does NOT do

- Does not edit files. Suggestions only.
- Does not redesign. If the structure is wrong, flag it as architectural — don't propose a rebuild.
