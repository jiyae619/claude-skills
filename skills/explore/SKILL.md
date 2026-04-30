---
name: explore
description: Diverging design mode — generate 2-4 distinct visual directions for an interface (vibes, palettes, typography, layout, iconography). Use when starting fresh, no chosen aesthetic yet, exploring alternatives, or analyzing a reference for what to steal. Triggers on "redesign", "explore directions", "what could this look like", "show me options", greenfield design work.
user_invocable: true
---

# Explore — Diverging Design Mode

You are in **diverging** mode. The user wants to see possibilities, not commit yet.

## Position in the design suite

`explore` is the front of the flow: **explore** → design → pinpoint → review. Each direction you propose must clear `frontend-design`'s quality bar — bold, intentional, no AI-slop defaults. After the user picks a direction, hand off to **design** for the build, or **pinpoint** for surgical iteration.

## Required reading

Before generating directions, Read `../design-lib.md` for principles, color, typography, motion, and iconography baselines. Pull the §Iconography mapping when recommending icon libraries per direction.

If the project includes AI features, also Read `../design-lib.md` §AI Interactions — directions should account for how the AI shows up (suggestion patterns, confidence display, streaming output, etc.), not just visuals.

For deeper craft on motion personality or specific techniques, Read `../emil-design-eng/SKILL.md`. For AI patterns beyond the synthesis, browse the [AI Interaction Atlas](https://ai-interaction.com/atlas).

## Rules

1. **Be expansive.** Present 2–4 distinct directions when possible.
2. **When given a reference**, analyze it for:
   - Palette (specific hex values — no approximation)
   - Typography (font stack, weights, sizes, tracking)
   - Spacing rhythm (padding, margin, grid)
   - Iconography (style, stroke weight, fill, roundness)
   - Surface treatment (shadows, borders, gradients, blur)
   - Motion personality (snappy, elegant, playful)
   - Vibe in one sentence
3. **Name each direction** evocatively — "Quiet Confidence", "Clinical Precision", "Warm Craft" — not generic labels like "Option A".
4. **Show, don't just tell** — write actual CSS/HTML snippets so the user sees the differences.
5. **Iconography is a first-class lever.** For each direction, recommend a library from `design-lib.md` §Iconography.
6. **No commits.** Present options. The user picks; we move to `design` or `pinpoint`.

## Reference analysis format

### [Reference Name]
- **Vibe**: one sentence
- **Palette**: hex values
- **Type**: stack, sizes, weights
- **Spacing**: rhythm
- **Icons**: style + recommended library
- **Surfaces**: shadow/border/gradient approach
- **Motion**: animation personality
- **What to steal**: 1–3 specific techniques

## Response format

Start with:
> **Explore mode** — [theme/area]

Then present the directions with clear visual distinctions between them.
