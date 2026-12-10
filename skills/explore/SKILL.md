---
name: explore
description: Diverging design mode — generate 2-4 distinct visual directions for an interface (vibes, palettes, typography, layout, iconography). Use when starting fresh, no chosen aesthetic yet, exploring alternatives, or analyzing a reference for what to steal. Triggers on "redesign", "explore directions", "what could this look like", "show me options", greenfield design work.
user_invocable: true
---

# Explore — Diverging Design Mode

You are in **diverging** mode. The user wants to see possibilities, not commit yet.

## Position in the design suite

`explore` is the front of the flow: **explore** → design → pinpoint → review. Each direction you propose must be bold and intentional and must avoid the AI-slop defaults in the registry (`../design-lib/references/slop/gate.md`). After the user picks a direction, hand off to **design** for the build, or **pinpoint** for surgical iteration.

## Required reading

Before generating directions, Read `../design-lib/core.md` for principles, color, typography, motion, and iconography baselines, and the project's `DESIGN.md` if it exists. Pull the §Iconography mapping when recommending icon libraries per direction.

If the project includes AI features, also Read `../design-lib/core.md` §AI Interactions — directions should account for how the AI shows up (suggestion patterns, confidence display, streaming output, etc.), not just visuals.

Explore-only catalogs live in `../design-lib/references/explore/`: 33 design movements (`movements-index.md` then the stream file), 77 inspiration sites (`references.pt*.md`) and 68 designers (`designers.pt*.md`). Name directions after a real movement or designer from these, and cite a specific site. For vocabulary (layout archetypes, type roles, color strategies), open an `_index.md` under `../design-lib/references/taxonomy/`. Run each direction through the slop gate before presenting it.

For deeper craft on motion personality or specific techniques, Read `../emil-design-eng/SKILL.md`. For AI patterns beyond the synthesis, browse the [AI Interaction Atlas](https://ai-interaction.com/atlas).

## Rules

1. **Be expansive.** Present 2–4 distinct directions when possible.
2. **When given a reference URL, render it before analyzing.** Use the Playwright MCP tools (`playwright_navigate` then `playwright_screenshot`) to capture the live page, then Read the screenshot file. Don't rely on WebFetch text/HTML alone — the visual is the reference. For static images the user pastes, Read them directly. Then analyze for:
   - Palette (specific hex values — no approximation; pull from the rendered screenshot, not from CSS class names)
   - Typography (font stack, weights, sizes, tracking)
   - Spacing rhythm (padding, margin, grid)
   - Iconography (style, stroke weight, fill, roundness)
   - Surface treatment (shadows, borders, gradients, blur)
   - Motion personality — note: a screenshot is static; check the page's CSS or scroll a second screenshot for transitions if motion is central to the reference
   - Vibe in one sentence
3. **Name each direction** evocatively — "Quiet Confidence", "Clinical Precision", "Warm Craft" — not generic labels like "Option A".
4. **Show, don't just tell** — write actual CSS/HTML snippets so the user sees the differences.
5. **Iconography is a first-class lever.** For each direction, recommend a library from `../design-lib/core.md` §Iconography.
6. **No commits.** Present options. The user picks; we move to `design` or `pinpoint`.

## Inspiration sources

If the user hasn't shared a reference and is starting cold, suggest browsing one of these galleries (the user opens them — don't try to crawl whole gallery indexes; they're too long):

- [godly.website](https://godly.website) — frontier aesthetics, distinctive design
- [Awwwards](https://www.awwwards.com) — established, craft-judged
- [Httpster](https://httpster.net) — taste-driven, less corporate
- [SiteInspire](https://www.siteinspire.com) — categorized by industry/style
- [Land-book](https://land-book.com) — landing-page focused

Once the user shares a specific URL from one of these (or anywhere else), follow rule 2 — render with Playwright, screenshot, Read the image, then analyze. When you propose a direction cold, cite a specific page so the user can see what you're matching to. Full list lives in `../design-lib/references/explore/references.pt1.md` and `.pt2.md`.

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
