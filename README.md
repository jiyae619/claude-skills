# claude-skills

A small collection of Claude Code skills I use day-to-day, mostly for design work.

## What's in here

### Design suite (mine)

- **`design/`** — auto-trigger dispatcher. Catches broad design language ("redesign this," "polish this," "what icons should I use") and routes to the right sub-skill so I don't have to remember which slash to use.
- **`diverge/`** — diverging design mode. Broad exploration of vibes, palettes, typography, iconography, layout. Presents 2–4 considered directions with reasoning, not raw AI variants.
- **`converge/`** — converging design mode. Surgical edits on a chosen direction. Only touches what's pointed to. Versions every change.
- **`design-review/`** — pre-ship design review on UI code. Checks animations, surfaces, typography, performance, accessibility, and anti-AI-slop patterns.
- **`icons/`** — icon library reference + vibe-to-library mapping. Curated list across SF Symbols, Material, Lucide, Phosphor, Radix, Tabler, Heroicons, Iconoir, Untitled UI, and more.

### Third-party (included with attribution)

- **`humanizer/`** — rewrite AI-generated text to sound natural. Strips filler, hedging, sales-pitch tone. Customized version of [github.com/blader/humanizer](https://github.com/blader/humanizer).
- **`emil-design-eng/`** — Emil Kowalski's design engineering philosophy. Source: [github.com/emilkowalski/skill](https://github.com/emilkowalski/skill). For deeper context, see Emil's course at [animations.dev](https://animations.dev/).
- **`make-interfaces-feel-better/`** — Jakub Krehel's "Details that make interfaces feel better." Source: [github.com/jakubkrehel/make-interfaces-feel-better](https://github.com/jakubkrehel/make-interfaces-feel-better).

## Companion skills (install separately)

The design suite calls into a few skills that aren't redistributed here. Install them from their official sources before using `diverge` or the `design` dispatcher's BUILD path:

- **`frontend-design`** (Anthropic, Apache 2.0) — distinctive production-grade UI generator. Source: [anthropics/skills](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md). The `diverge` skill treats `frontend-design`'s philosophy as the quality bar for every direction it proposes, and `design` invokes it for from-scratch builds.

## Install

Skills go in `~/.claude/skills/` (global, all projects) or `<project>/.claude/skills/` (scoped to one project).

### Global install

```bash
git clone https://github.com/AsimSayed/claude-skills.git ~/.claude-skills-source
cp -r ~/.claude-skills-source/skills/* ~/.claude/skills/
```

### Project-scoped install

```bash
mkdir -p .claude/skills
cp -r /path/to/claude-skills/skills/<skill-name> .claude/skills/
```

### Pick and choose

You don't have to install all of them. The design suite (`diverge`, `converge`, `design`, `design-review`, `icons`) is designed to work together — `design` dispatches to the others. Installing `design` alone won't do much without the others present.

`humanizer`, `emil-design-eng`, and `make-interfaces-feel-better` work standalone.

## How the design suite works

Just describe what you want — `design` catches broad design language and invokes the right sub-skill silently. No menu, no picking.

| You say… | What fires |
|---|---|
| "redesign this hero" / "explore directions" | `diverge` |
| "make this cleaner" / "polish this" | `converge` |
| "review this UI before shipping" | `design-review` |
| "what icons fit this vibe" | `icons` |
| Explicit `/diverge`, `/converge`, etc. | bypass `design`, go direct |

For new design skills you install later, add a routing rule to `skills/design/SKILL.md` rather than relying on a new top-level slash command. Keeps the surface clean.

## License

Skills authored by me are MIT — use, fork, modify freely.

Third-party skills (`humanizer`, `emil-design-eng`, `make-interfaces-feel-better`) are included under their original licenses; consult the source repos linked above for terms.
