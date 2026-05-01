# Design Library

Synthesized reference for the design suite (`explore`, `design`, `pinpoint`, `review`). Tier 1 — fast synthesis. For deeper craft, follow the **For depth** pointers to `emil-design-eng/SKILL.md` and `make-interfaces-feel-better/SKILL.md`.

**Section contract.** New entries fit one of these nine headings — no others. If something doesn't fit, it probably belongs in a Tier-2 file.

---

## Principles

- Taste is trained, not innate. Build a reference vocabulary before generating.
- Unseen details compound. Polish in the small moves wins the overall feel.
- Beauty is leverage. In a world where everything works, taste is the differentiator.
- One bold aesthetic decision the viewer will remember — typography, color, motion, or layout.
- Implementation complexity matches aesthetic ambition. Maximalist needs effects; minimalist needs precision.
- **Anti-AI-slop defaults to avoid:**
  - Inter / Roboto / Arial / system-ui as default body font (use only if intentional)
  - Purple-on-white gradient backgrounds; cliched AI palettes
  - Centered hero + 3-column feature grid as default layout
  - Flat fill backgrounds without atmosphere

## Color

- Extract specific hex values when analyzing references — never approximate.
- Layered transparency over flat fills for depth and atmosphere.
- Background should have texture: gradient mesh, noise, blur, layered transparency.
- Match contrast to context (text on color → check WCAG AA at minimum).

## Typography

- Apply `-webkit-font-smoothing: antialiased` to root on macOS for crisper text.
- Headings use `text-wrap: balance`. Body uses `text-wrap: pretty` to avoid orphans.
- Dynamic numbers use `font-variant-numeric: tabular-nums` to prevent layout shift.
- Avoid generic system fonts unless intentional. Type is a primary aesthetic lever (font, weight, tracking, scale).
- Establish a clear scale (e.g. major-third, perfect-fourth) — don't pick sizes ad hoc.

## Spacing

- **Concentric border radius:** outer = inner + padding. Mismatched nested radii is the most common "feels off" cause.
- Optical alignment over geometric centering for icons, asymmetric shapes, play triangles.
- Minimum 40×40px hit area on interactive elements. Extend with a pseudo-element if the visible target is smaller.
- Consistent rhythm — pick a base unit (4px or 8px) and stick to it.
- Hit areas of two interactive elements never overlap.

## Surfaces

- **Shadows over borders** for depth. Layer multiple transparent `box-shadow` values for natural gradient. Borders OK for explicit dividers.
- Subtle 1px low-opacity outline on images for consistent depth on any background.
- Backgrounds get atmosphere: gradient mesh, noise texture, blur layers — never a flat fill by default.

## Motion

- **Never `transition: all`** — specify exact properties (`transition-property: opacity, scale`).
- Enter animations: split content into semantic chunks, stagger with ~100ms delay.
- Exit animations: subtle (small fixed `translateY`, not full height). Softer than enters.
- Never start from `scale(0)` — use `scale(0.95)` with `opacity: 0`.
- Easing: `ease-out` for enters; `ease-in-out` for movement. Custom curves over browser defaults.
- UI animations under 300ms.
- Respect `prefers-reduced-motion`.
- Hover states gated behind `@media (hover: hover)` — touch devices shouldn't get sticky hovers.
- Buttons: `scale(0.96)` on `:active` for tactile feedback. Never go below `0.95` — feels exaggerated.
- Popovers are origin-aware (animate from their trigger). Modals stay centered.
- Animate only `transform`, `opacity`, `filter` — GPU-compositable.
- `will-change` only on transform/opacity/filter, only when first-frame stutter is observed. Never `will-change: all`.
- CSS transitions for interruptible interactive state. Reserve keyframes for one-shot staged sequences.
- Skip enter animations on first page render (`initial={false}` on `AnimatePresence`).

### Recipe: contextual icon animations

When swapping an icon between two states (e.g. play↔pause, copy↔check), animate `opacity`, `scale`, and `blur` instead of toggling visibility. Use these exact values:

- `scale`: `0.25` → `1`
- `opacity`: `0` → `1`
- `blur`: `4px` → `0`

**If the project has `motion` or `framer-motion`** in `package.json`:
```js
transition: { type: "spring", duration: 0.3, bounce: 0 }
```
`bounce` must always be `0`.

**If no motion library is installed**, keep both icons in the DOM (one absolute-positioned), cross-fade with CSS transitions using `cubic-bezier(0.2, 0, 0, 1)`. Gives both enter and exit animations with zero dependencies.

**For depth** — spring configs, clip-path techniques (tabs, hold-to-delete, image reveals), gesture damping, WAAPI, the Sonner build principles: Read `emil-design-eng/SKILL.md` §Spring Animations, §clip-path, §Gesture and Drag Interactions, §Performance Rules.

## Iconography

### Default libraries (start here)

- **Apple SF Symbols** — native macOS/iOS, 5000+, variable weight, multicolor, accessibility built-in.
- **Material Symbols** — web cross-platform default, massive coverage, four variants (outlined, rounded, sharp, two-tone).

### Indie libraries (well-crafted)

- **Lucide** — 1500+, clean minimal stroked, modern SaaS. `lucide.dev`
- **Phosphor** — 1200+ in 6 weights (thin → fill → duotone), friendly, versatile. `phosphoricons.com`
- **Radix Icons** — 300+, crisp 15×15, designed for UI components.
- **Tabler** — 5000+, configurable stroke, professional.
- **Heroicons** — Tailwind companion, four size variants (24/24/20/16).
- **Iconoir** — 1500+, slightly rounded, indie/warm/personal.
- **Untitled UI** — premium SaaS, paid, very high quality.
- **Simple Icons** — 3000+ brand/logo icons.
- **Remix Icon** — 2800+, neutral system-style.

### Vibe → library mapping

| Vibe | Primary | Secondary |
|---|---|---|
| Clinical / precise | Radix | Lucide |
| Warm / approachable | Phosphor (regular) | Iconoir |
| Bold / confident | Phosphor (bold or fill) | Tabler |
| Minimal / quiet | Lucide | Heroicons outline |
| Native Apple | SF Symbols | — |
| Enterprise SaaS | Heroicons | Untitled UI |
| Indie / craft | Iconoir | Phosphor (duotone) |
| Playful | Phosphor (duotone) | Remix Icon |
| Accessibility-forward | SF Symbols | Material Symbols |

## Accessibility

- Semantic HTML structure first; ARIA only where semantics aren't enough.
- Keyboard navigable — every interactive element reachable and operable.
- Visible focus indicators. Never `outline: none` without a replacement.
- Color contrast meets WCAG AA at minimum (4.5:1 body, 3:1 large text).
- Screen-reader-friendly content order matches visual order.
- Respect `prefers-reduced-motion` — provide a stripped-down motion path.
- Touch device hover states: gate behind `@media (hover: hover)`.

**For depth** — reduced-motion implementation patterns, touch hover edge cases: Read `emil-design-eng/SKILL.md` §Accessibility.

## AI Interactions

For interfaces where AI generates, classifies, extracts, or acts. Apply alongside the visual-craft sections above — they're orthogonal.

### Trust & transparency

- **Label AI-generated content.** Distinct visual treatment (badge, tag, subtle marker) so users know what's machine-produced vs human-authored.
- **Show provenance.** For extraction, link to source spans. For synthesis, cite sources inline. For decisions, surface "based on X, Y, Z."
- **Communicate confidence.** For classifiers, show confidence scores or thresholds. For generation, use hedged language ("seems to be", "likely") when uncertainty is real. Below-threshold output routes to human review, never silent auto-act.
- **Disclose data flow.** What's sent to which model, where it goes, what's retained — visible, not buried in TOS.

### Generation & feedback states

- **Stream output >2s.** Token-by-token or progressive render. Show a cancel affordance.
- **Pick the right loading metaphor:** skeleton for known-shape responses; streaming text for generative; spinner only for short opaque waits (<2s).
- **Show approximate cost/wait** for expensive operations. Don't surprise users with a 30s wait or a $2 charge.

### Human-in-the-loop

- **AI suggestions are proposals, not commits.** Provide accept / reject / edit / regenerate per item.
- **Diff/compare on AI rewrites.** Inline color-coded or side-by-side. The user must be able to see what changed.
- **Multi-select for bulk decisions** when AI processes many items (suggestions list, batch tagging).
- **Persist user corrections.** When the user overrides AI output, that's a signal — feed it back into context or model preferences.

### Failure modes

- **Explain refusals.** When the model declines, say why (policy, capability, missing context) and offer a next step (rephrase, switch tool, escalate to human).
- **Never silently fall back.** Surface mode changes — "answering from cache", "model unavailable, using rule-based fallback."
- **Hallucination guards on factual extraction.** Link to source spans. Add "verify before use" affordance for high-stakes claims. Don't auto-act on low-confidence extracted data.
- **Errors are designable.** Generic "something went wrong" is a failure of design, not infrastructure.

### Touchpoint defaults

- **Forms** for structured/short input where the schema is known.
- **Chat** for exploratory/iterative work where the next step depends on the last answer.
- **Commands / palette** for expert users who know what they want and just need speed.
- **Don't default to chat** for everything. Chat is right when the conversation itself is the point — not as a universal wrapper.
- **Multi-turn state visible.** Show what's in conversation memory; allow "start fresh" without page reload.

**For depth** — full taxonomy of AI tasks with per-task `ux_notes` (risk, tip, anti-patterns), human task patterns, constraint catalog (privacy, latency, content safety, audit log, attribution, streaming, error handling), touchpoint matrix: browse the [AI Interaction Atlas](https://github.com/quietloudlab/ai-interaction-atlas) (live: [ai-interaction.com](https://ai-interaction.com/atlas)). The Atlas is a web app/npm package rather than a markdown skill, so reference it directly when designing AI features rather than expecting a Read.

---

## Tier-2 deep references

When the synthesis above isn't enough:

- **`emil-design-eng/SKILL.md`** — Emil Kowalski's full philosophy. Spring animations, clip-path techniques, gesture interactions, CSS transform mastery, performance rules, the Sonner build principles, debugging animations.
- **[AI Interaction Atlas](https://github.com/quietloudlab/ai-interaction-atlas)** (Brandon Harwood / quietloudlab) — taxonomy and per-task UX notes for AI interaction design. AI tasks, human tasks, constraints, touchpoints. Browsable at [ai-interaction.com/atlas](https://ai-interaction.com/atlas).
- **[DESIGN.md spec](https://github.com/google-labs-code/design.md)** (Google Labs) — per-project design-token format (YAML frontmatter + prose). When a project ships a `DESIGN.md`, the four working skills should Read it first for *locked tokens*, then apply `design-lib.md` for *craft principles*. Spec at [stitch.withgoogle.com/docs/design-md](https://stitch.withgoogle.com/docs/design-md/specification).

### Inspiration sources

Browsable galleries for visual references — not Read by the agent, for the user (and `explore`) to point at when generating directions:

- **[godly.website](https://godly.website)** — frontier aesthetics, distinctive and bold design.
- **[Awwwards](https://www.awwwards.com)** — established, craft- and innovation-judged. Broad coverage.
- **[Httpster](https://httpster.net)** — taste-driven curation, less corporate / more indie.
- **[SiteInspire](https://www.siteinspire.com)** — categorized by industry, style, and type. Useful when you know the vibe but not the example.
- **[Land-book](https://land-book.com)** — landing-page focused.

When `explore` proposes a direction, cite a specific page from one of these so the user can look at the same reference.
