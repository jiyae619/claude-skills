# claude-skills

A small collection of Claude Code skills I use day-to-day, mostly for design work.

## What's in here

### Design suite (mine)

A four-phase flow over a shared reference library:

```
explore → design → pinpoint → review
              ↑
       design-lib.md
```

- **`design-lib.md`** — single consolidated reference. Synthesized principles, color, typography, spacing, surfaces, motion, iconography, accessibility, AI interactions. Read on demand by the four working skills. Strict 9-section outline; new content fits an existing heading or doesn't go in.
- **`explore/`** — diverging mode. Generates 2–4 distinct visual directions (vibe, palette, typography, layout, iconography) with reasoning. Front of the flow when there's no chosen aesthetic yet.
- **`design/`** — build mode. Takes a chosen direction and produces structured UI code — hierarchy, alignment, components, layout. Honors the locked-in choices from `explore`.
- **`pinpoint/`** — converging mode. Surgical edits on specific elements. Only touches what's pointed to. Versions every change.
- **`review/`** — pre-ship audit. Renders the page, runs a foot-gun grep, walks `design-lib.md` as a verification checklist, and produces an editable review HTML (chat-side table only on request). Doesn't edit source; runs a regression screenshot pass after approved fixes are applied. Project-specific checks live in `review/references/project-footguns.md`.

The four working skills have sharp non-overlapping `description:` fields, so Claude Code auto-routes based on what you say — no dispatcher needed.

### Third-party (included with attribution, kept as Tier-2 deep references)

`design-lib.md` is the fast synthesis. When the synthesis isn't enough, the working skills pull from these:

- **`emil-design-eng/`** — Emil Kowalski's design engineering philosophy. Spring animations, clip-path techniques, gestures, performance, the Sonner build principles. Source: [github.com/emilkowalski/skill](https://github.com/emilkowalski/skill). Course: [animations.dev](https://animations.dev/).
- **`humanizer/`** — rewrite AI-generated text to sound natural. Standalone, unrelated to the design suite. Customized version of [github.com/blader/humanizer](https://github.com/blader/humanizer).

### Utilities (standalone, not part of the design suite)

- **`figma-design-system-extractor/`** — audits a live page and produces a Figma-ready design system spec (tokens, foundations, components). Works standalone.

### Private notes

Any `*.local.md` file is git-ignored. Skills load one when it sits next to them (for example `humanizer/voice.local.md`, `review/references/project-footguns.local.md`), so personal voice notes and project-specific checks stay out of this public repo.

### Credits absorbed into `design-lib.md`

- Jakub Krehel's [Details that make interfaces feel better](https://github.com/jakubkrehel/make-interfaces-feel-better) — most of the polish principles (concentric radius, optical alignment, hit areas, scale-on-press, tabular numbers, text wrapping, image outlines) and the contextual icon-animation recipe (verbatim) are now in `design-lib.md`. The standalone skill was retired to avoid duplication; attribution stays here.

## External references (not installed — linked from `design-lib.md`)

These are referenced as Tier-2 depth from `design-lib.md` but live elsewhere:

- **[AI Interaction Atlas](https://github.com/quietloudlab/ai-interaction-atlas)** (Brandon Harwood / quietloudlab, Apache 2.0) — taxonomy of AI tasks, human tasks, constraints, and touchpoints with per-task UX notes (risk, tip, anti-patterns). The synthesis is in `design-lib.md` §AI Interactions; the full browsable taxonomy is at [ai-interaction.com/atlas](https://ai-interaction.com/atlas).
- **[DESIGN.md spec](https://github.com/google-labs-code/design.md)** (Google Labs, Apache 2.0) — per-project design-token file format (YAML + prose). Orthogonal to `design-lib.md` — when a project ships a `DESIGN.md`, the four working skills Read it first for locked tokens, then apply `design-lib.md` for craft principles.

## Install

Skills go in `~/.claude/skills/` (global, all projects) or `<project>/.claude/skills/` (scoped to one project).

### Global install

```bash
git clone https://github.com/jiyae619/claude-skills.git ~/.claude-skills-source
cp -r ~/.claude-skills-source/skills/* ~/.claude/skills/
```

### Project-scoped install

```bash
mkdir -p .claude/skills
cp -r /path/to/claude-skills/skills/<skill-name> .claude/skills/
cp /path/to/claude-skills/skills/design-lib.md .claude/skills/
```

The four working skills (`explore`, `design`, `pinpoint`, `review`) Read `../design-lib.md` at runtime — install it alongside them.

### Pick and choose

The design suite is designed to work together — `explore`, `design`, `pinpoint`, `review`, plus `design-lib.md`. Installing one without the library won't break anything but loses the shared reference. The Tier-2 deep reference (`emil-design-eng`) is optional and only loaded when a working skill chooses to.

`humanizer` works standalone.

## How the design suite works

Just describe what you want — Claude Code routes to the right skill based on its `description:` field.

| You say… | What fires |
|---|---|
| "redesign this hero" / "explore directions" / "what could this look like" | `explore` |
| "build this design" / "implement this" / "turn this into React" | `design` |
| "polish this" / "tweak the spacing" / "make this cleaner" | `pinpoint` |
| "review this before shipping" / "audit this" / "feels off" | `review` |

Each working skill Reads `design-lib.md` for the relevant section(s) and only pulls from `emil-design-eng/` when depth beyond the synthesis is needed.

## Adding to the library

`design-lib.md` has a strict 9-section outline: Principles, Color, Typography, Spacing, Surfaces, Motion, Iconography, Accessibility, AI Interactions. New entries fit one of those headings. If something doesn't fit, it probably belongs in a Tier-2 deep reference.

## License

Skills authored by me are MIT — use, fork, modify freely.

Third-party skills (`humanizer`, `emil-design-eng`) are included under their original licenses; consult the source repos linked above for terms.
