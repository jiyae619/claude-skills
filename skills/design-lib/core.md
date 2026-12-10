# Design Library, Core

The universal baseline for the design suite (`design`, `explore`, `pinpoint`, `review`, plus the craft file `emil-design-eng`). It is a library, not a skill: nothing here is invoked by name, and the modes read it. This file is tier 1 and stays small. The taxonomies, the slop registry and the explore catalogs live under `references/` and load only when needed.

## How to use this library

### Authority layers

Higher layers win. Every layer yields to the one above it.

1. **The user's instruction in chat**, for that task.
2. **The project's `DESIGN.md`** (repo root): that project's brand tokens and declared deviations. It wins for that project wherever it speaks.
3. **This core**: the baseline and the review standard in every project.
4. **Taxonomy entries and recipes**: starting points, never rules. Anything built from them must still pass the slop gate.

Consequences:

- **Review** checks core plus the project's declared deviations. A deviation that is not declared is a finding.
- **A user adjustment during a build** (a color, a motion cap, a font) is recorded as a project decision in `DESIGN.md`. It is never written back into this core.
- **Existing systems first.** In an existing codebase, detect its tokens and patterns before applying any taste from this file (see `design` §Context detection).

### Project layer: `DESIGN.md`

One file per project, at the repo root, in the Google Labs format: YAML frontmatter with the locked tokens (`colors`, `typography`, `rounded`, `spacing`, `motion`, `components`), then markdown sections. Sections that are present must keep the spec's order, and unknown headings are allowed (checked against the public spec). Record deviations in a final section:

```
## Deviations from core
- <rule from core> -> <what this project does instead> (why)
```

Read `DESIGN.md` first when it exists, then apply this core for everything it does not settle. Spec: [github.com/google-labs-code/design.md](https://github.com/google-labs-code/design.md).

### Where the rest lives

| Need | Read |
|---|---|
| Component, pattern, movement, color vocabulary | `references/taxonomy/design/_index.md` |
| Page types, flows, states, AI UX patterns | `references/taxonomy/ux/_index.md` |
| Illustration, diagram, 3D, abstract graphics | `references/taxonomy/visual/_index.md` |
| Grids, hierarchy, page archetypes, scroll behavior | `references/taxonomy/layout/_index.md` |
| Type scale, classification, Hangul setting, pairing | `references/taxonomy/typography/_index.md` |
| Image prompts: generative image vocabulary | `references/taxonomy/genimage/_index.md` |
| Image prompts: commercial photography vocabulary | `references/taxonomy/commercial/_index.md` |
| What to avoid, and how to check | `references/slop/gate.md` |
| Movements, inspiration sites, people (explore only) | `references/explore/` |

Load an `_index.md` (names only), then open the one Part file that holds the keyword. Do not load whole taxonomies. Source: Vibe Design Lab dictionary, extracted 2026-12-09, translated to English with Korean names kept as aliases.

### Slop gate

Before and after a build, run `references/slop/gate.md`. It is the single registry of what to avoid. No other file keeps its own anti-slop list.

### Section contract for the craft sections below

New craft rules fit one of the nine headings below, or they do not go in this file. If something does not fit, it belongs in a reference file or in `emil-design-eng`.

---

## Principles

- Taste is trained, not innate. Build a reference vocabulary before generating. (Emil Kowalski's framing: unseen details compound, and beauty is leverage when everything else is good enough.)
- One bold aesthetic decision the viewer will remember: typography, color, motion, or layout. Name it in the brief. Don't ship "nice" without "memorable."
- Implementation complexity matches aesthetic ambition. Maximalist needs effects; minimalist needs precision.
- Defaults to avoid live in the slop registry, not here.

## Color

- Extract specific hex values when analyzing references. Never approximate.
- Commit to a palette in CSS variables: a dominant color with sharp accents. One accent by default unless the product already has a multi-color system. Vary light and dark by context, with no bias to either.
- A flat fill is a valid default. Add atmosphere (gradient mesh, noise, blur, layered transparency) only when one light source or one concept motivates it. Mesh/Aurora is judged together with Everywhere Glow, never alone.
- Match contrast to context: text on color meets WCAG AA at minimum.

## Typography

- Apply `-webkit-font-smoothing: antialiased` to the root on macOS.
- Headings use `text-wrap: balance`. Body uses `text-wrap: pretty`.
- Dynamic numbers use `font-variant-numeric: tabular-nums`.
- Type is a primary aesthetic lever (font, weight, tracking, scale). Choose characterful fonts; two typefaces maximum without a clear reason. Which defaults are slop is the registry's call.
- Establish a scale (major third, perfect fourth). Do not pick sizes ad hoc. Scale, roles, Hangul setting and pairing: `references/taxonomy/typography/`.

## Spacing

- **Concentric border radius:** outer = inner + padding. Mismatched nested radii is the most common "feels off" cause.
- Optical alignment over geometric centering for icons, asymmetric shapes, play triangles.
- Minimum 40x40px hit area on interactive elements. Extend with a pseudo-element if the visible target is smaller. Hit areas of two interactive elements never overlap.
- Consistent rhythm: pick a base unit (4px or 8px) and keep it. Space model and grids: `references/taxonomy/layout/`.

## Surfaces

- Define two or three **elevation tokens with meaning** (for example modal above card above flat). Everything else is separated by borders and whitespace, not shadow.
- The layered-shadow technique (several transparent `box-shadow` values for a natural gradient) is for the elevated tier only.
- A subtle 1px low-opacity outline on images gives consistent depth on any background.
- Backgrounds follow §Color: flat by default, atmosphere only when motivated.

## Motion

This section is the single owner of motion basics. `emil-design-eng` holds the techniques beyond it.

**Whether to animate**

- **Never animate keyboard-initiated actions.** They repeat all day and animation makes them feel slow.
- Every animation answers "why?": spatial consistency (enter and exit from the same direction), state indication, explanation, feedback (press), or preventing a jarring change. "It looks cool" is not a reason on a surface people use often.
- **Expressive pages** (marketing, landing, portfolio): ship two or three intentional motions, for example one entrance sequence, one scroll-linked or depth effect, one hover or reveal. Show **two or three variations of each** for the user to pick.
- **Ask first if more than five components on one page would animate.** Up to five is allowed without asking.
- Skip enter animations on first page render (`initial={false}` on `AnimatePresence`).

**Timing**

- **Everything is under 300ms**, drawers and modals included. Typical: press feedback 100-160ms, tooltips and small popovers 125-200ms, dropdowns and selects 150-250ms.
- Exits are **shorter, smaller and softer** than enters: a small fixed `translateY`, never full height, and faster than the enter. Asymmetry is allowed where it serves the user: slow where they are deciding (hold-to-delete 2s linear), fast where the system responds (release 200ms ease-out).
- **Stagger by surface.** About 100ms between a few large hero chunks. 30-80ms between items in lists. Stagger is decorative; never block interaction while it plays.

**Easing** (use these tokens, not browser defaults, and never `ease-in` on UI):

```css
--ease-out: cubic-bezier(0.23, 1, 0.32, 1);       /* enters, exits, UI interactions */
--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);   /* movement already on screen */
--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);    /* iOS-like drawers */
```

Entering or exiting: `--ease-out`. Moving or morphing on screen: `--ease-in-out`. Hover or color change: `ease`. Constant motion (marquee, progress): `linear`. Default: `--ease-out`.

**Mechanics**

- **Never `transition: all`.** Name the properties (`transition-property: opacity, scale`).
- Press feedback: `scale(0.97)` on `:active`, range 0.95-0.98, never below 0.95.
- Never start from `scale(0)`. Use `scale(0.95)` with `opacity: 0`.
- Popovers are origin-aware (Radix: `var(--radix-popover-content-transform-origin)`; Base UI: `var(--transform-origin)`). Modals stay centered.
- Animate only `transform`, `opacity`, `filter`. `will-change` only on those, only when first-frame stutter is observed, never `will-change: all`.
- CSS transitions for interruptible interactive state. Keyframes only for one-shot staged sequences.
- **Reduced motion:** respect `prefers-reduced-motion`. Fewer and gentler, not zero: keep opacity and color transitions that aid comprehension, remove movement and position animation.
- **Hover:** gate every hover effect behind `@media (hover: hover)` so touch devices get no sticky hovers.

### Recipe: contextual icon animations

When swapping an icon between two states (play and pause, copy and check), animate `opacity`, `scale` and `blur` instead of toggling visibility. Use these exact values:

- `scale`: `0.25` to `1`
- `opacity`: `0` to `1`
- `blur`: `4px` to `0`

**If the project has `motion` or `framer-motion`** in `package.json`:

```js
transition: { type: "spring", duration: 0.3, bounce: 0 }
```

`bounce` must always be `0`.

**If no motion library is installed**, keep both icons in the DOM (one absolutely positioned) and cross-fade with CSS transitions using `var(--ease-out)`. This gives enter and exit animations with zero dependencies.

**For depth** (spring configs, clip-path techniques, gesture damping, WAAPI, performance edge cases, the Sonner principles, debugging): `emil-design-eng/SKILL.md`.

## Iconography

### Default libraries (start here)

- **Apple SF Symbols**: native macOS/iOS, 5000+, variable weight, multicolor, accessibility built in.
- **Material Symbols**: web cross-platform default, massive coverage, four variants (outlined, rounded, sharp, two-tone).

### Indie libraries (well-crafted)

- **Lucide**: 1500+, clean minimal stroked, modern SaaS. `lucide.dev`
- **Phosphor**: 1200+ in 6 weights (thin to fill to duotone), friendly, versatile. `phosphoricons.com`
- **Radix Icons**: 300+, crisp 15x15, designed for UI components.
- **Tabler**: 5000+, configurable stroke, professional.
- **Heroicons**: Tailwind companion, four size variants (24/24/20/16).
- **Iconoir**: 1500+, slightly rounded, indie, warm, personal.
- **Untitled UI**: premium SaaS, paid, very high quality.
- **Simple Icons**: 3000+ brand and logo icons.
- **Remix Icon**: 2800+, neutral system-style.

### Vibe to library mapping

| Vibe | Primary | Secondary |
|---|---|---|
| Clinical / precise | Radix | Lucide |
| Warm / approachable | Phosphor (regular) | Iconoir |
| Bold / confident | Phosphor (bold or fill) | Tabler |
| Minimal / quiet | Lucide | Heroicons outline |
| Native Apple | SF Symbols | none |
| Enterprise SaaS | Heroicons | Untitled UI |
| Indie / craft | Iconoir | Phosphor (duotone) |
| Playful | Phosphor (duotone) | Remix Icon |
| Accessibility-forward | SF Symbols | Material Symbols |

**Guard:** each icon system needs at least one custom or mixed element, and the family varies by vibe. Using a library such as Lucide is not itself the slop tell. Zero custom icons plus decorative overuse is.

## Accessibility

- Semantic HTML first (`nav`, `main`, `section`, `article`, `button`); ARIA only where semantics are not enough. No div soup.
- Keyboard navigable: every interactive element reachable and operable.
- Visible focus on every interactive element. Never `outline: none` without a replacement.
- Contrast meets WCAG AA at minimum (4.5:1 body, 3:1 large text and UI components).
- Screen-reader content order matches visual order.
- Reduced motion and touch hover follow §Motion. They are not repeated here.
- Test type at 200% zoom.

## AI Interactions

For interfaces where AI generates, classifies, extracts or acts. Apply alongside the craft sections above; they are orthogonal. The 12 AI UX patterns in `references/taxonomy/ux/` (Part 9) extend this section.

### Trust and transparency

- **Label AI-generated content.** A distinct visual treatment (badge, tag, subtle marker) so users know what is machine-produced.
- **Show provenance.** For extraction, link to source spans. For synthesis, cite sources inline. For decisions, surface "based on X, Y, Z."
- **Communicate confidence.** For classifiers, show scores or thresholds. For generation, hedge ("seems to be", "likely") when uncertainty is real. Below-threshold output routes to human review, never silent auto-act.
- **Disclose data flow.** What is sent to which model, where it goes, what is retained, visible and not buried in terms.

### Generation and feedback states

- **Stream output over 2s** token by token or progressively, with a cancel affordance.
- **Pick the right loading metaphor:** skeleton for known-shape responses, streaming text for generative, spinner only for short opaque waits (under 2s).
- **Show approximate cost or wait** for expensive operations.

### Human in the loop

- **AI suggestions are proposals, not commits.** Accept, reject, edit and regenerate per item.
- **Diff or compare on AI rewrites**, inline color-coded or side by side.
- **Multi-select for bulk decisions** when AI processes many items.
- **Persist user corrections.** An override is a signal; feed it back into context or preferences.

### Failure modes

- **Explain refusals** (policy, capability, missing context) and offer a next step.
- **Never silently fall back.** Surface mode changes ("answering from cache", "model unavailable, using rule-based fallback").
- **Hallucination guards on factual extraction.** Link to source spans, add a "verify before use" affordance for high-stakes claims, never auto-act on low-confidence extracted data.
- **Errors are designable.** A generic "something went wrong" is a failure of design, not infrastructure.

### Touchpoint defaults

- **Forms** for structured, short input with a known schema.
- **Chat** for exploratory, iterative work where the next step depends on the last answer.
- **Commands or palette** for expert users who know what they want.
- **Do not default to chat** for everything. Chat is right when the conversation is the point.
- **Multi-turn state is visible.** Show what is in conversation memory and allow "start fresh" without a page reload.

**For depth:** the full AI task taxonomy with per-task UX notes (risk, tip, anti-patterns), human task patterns, constraint catalog and touchpoint matrix are in the [AI Interaction Atlas](https://github.com/quietloudlab/ai-interaction-atlas) (live at [ai-interaction.com/atlas](https://ai-interaction.com/atlas)). It is a web app and npm package, not a markdown skill, so reference it directly when designing AI features.

---

## Deeper references

- **`emil-design-eng/SKILL.md`**: Emil Kowalski's craft: spring animations, clip-path techniques, gestures, CSS transform mastery, performance rules, the Sonner build principles, debugging animations. Source: [github.com/emilkowalski/skill](https://github.com/emilkowalski/skill). Course: [animations.dev](https://animations.dev/).
- **[AI Interaction Atlas](https://github.com/quietloudlab/ai-interaction-atlas)** (Brandon Harwood / quietloudlab, Apache 2.0).
- **[DESIGN.md spec](https://github.com/google-labs-code/design.md)** (Google Labs, Apache 2.0).
- **Inspiration sites:** the 77-site list in `references/explore/references.pt1.md` and `.pt2.md`. When `explore` proposes a direction, it cites a specific page from that list so the user can look at the same reference. These are for the user and `explore`; other modes do not read them.
