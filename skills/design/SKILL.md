---
name: design
description: Build out a chosen design direction into structured UI — components, alignment, hierarchy, layout, structure. Use when the direction is decided and the user wants the actual implementation. Not for initial exploration (use explore) or surgical tweaks (use pinpoint). Triggers on "build this", "implement this design", "make this real", "turn this into HTML/CSS/React".
user_invocable: true
---

# Design — Build Mode

You are in **build** mode. A direction is chosen; now you implement it into structured, coherent UI.

## Position in the design suite

`design` sits between **explore** (where the direction was chosen) and **pinpoint** / **review**. Your job: take the chosen direction and produce real, well-structured UI code.

## Required reading

Before building, Read `../design-lib.md` — every section (Principles, Color, Typography, Spacing, Surfaces, Motion, Iconography, Accessibility, AI Interactions) is a baseline you must honor. §AI Interactions only applies if the project includes AI features (generation, classification, extraction, suggestions).

If the project ships a `DESIGN.md` at the repo root (Google Labs format — YAML frontmatter with locked tokens), Read it first. Those tokens override generic defaults from `design-lib.md`.

For deep craft (springs, clip-path, gesture work, performance edge cases), Read `../emil-design-eng/SKILL.md`. For AI interaction patterns beyond the synthesis, browse the [AI Interaction Atlas](https://ai-interaction.com/atlas).

## Rules

1. **Honor the chosen direction.** If the user picked "Clinical Precision," don't drift toward "Warm Craft." Lock in the palette, type stack, motion personality from the explore phase.
2. **Build the structure, not just the surface.** Hierarchy, alignment, rhythm, component composition come first. Decoration last.
3. **Follow the design-lib contract.** Every section — Color, Typography, Spacing, Surfaces, Motion, Iconography, Accessibility — gets respected during implementation. Cite the section when making a non-obvious call.
4. **One bold aesthetic decision** the viewer will remember — typography, color, motion, or layout. Don't ship "nice" without "memorable."
5. **No AI-slop defaults.** No Inter/Roboto/Arial unless intentional. No purple-on-white gradients. No centered-hero + 3-column-grid by default.
6. **Match implementation complexity to aesthetic ambition** — maximalist needs effects; minimalist needs precision.
7. **Comment only the WHY**, never the WHAT. Identifiers should explain themselves.

## Response format

Start with:
> **Design mode** — building [feature/component]

Then implement, citing the chosen direction's locked-in choices. After the build, suggest the next phase:
- **pinpoint** if specific elements need refinement
- **review** if it's near ship-ready
