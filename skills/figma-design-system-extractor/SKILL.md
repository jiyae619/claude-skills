---
name: figma-design-system-extractor
description: Audit a live webpage and produce a structured design system spec (tokens, foundations, components) modeled on Figma + Atomic Design conventions. Use when the user asks to extract, derive, document, or scaffold a design system from an existing site, mockup, or rendered URL.
---

# Skill: Extract a Design System from a Live Webpage

## Purpose

Given a live webpage (URL, rendered DOM, or screenshot), produce a complete, Figma-ready design system spec: design tokens, foundations, components, naming, and documentation. The output should be detailed enough that a designer can reproduce it in Figma and an engineer can implement it in code.

## Inputs the Agent Should Gather

Before generating, confirm or infer:

1. **Source** — URL, HTML/CSS files, Figma file, or screenshot.
2. **Scope** — full site, a single page, or a feature area.
3. **Brand context** — name, voice, target audience, accessibility target (default: WCAG AA).
4. **Theming needs** — single mode, light + dark, multi-brand.
5. **Target framework** — design tool only (Figma), or also code (Tailwind, CSS variables, Style Dictionary, etc.).

If any of these are missing and would meaningfully change the output, ask once before proceeding.

---

## Workflow

### Step 1 — Audit the Page

Inspect the rendered page and extract raw visual data:

- **Colors**: every distinct fill, stroke, background, and text color. Capture hex + usage count.
- **Typography**: every font family, weight, size, line-height, letter-spacing combination. Capture per role (body, heading, caption, button, etc.).
- **Spacing**: padding, margin, and gap values. Look for a base unit (commonly 4px or 8px).
- **Radii**: every distinct border-radius.
- **Shadows / effects**: every box-shadow and blur value, grouped by depth.
- **Iconography**: icon set, sizes, stroke vs. filled.
- **Layout**: grid columns, gutters, max-widths, breakpoints.

If working from a URL, use Playwright or `curl` + parse the computed styles. If working from a screenshot, sample colors and estimate spacing from visible rhythm.

### Step 2 — Reduce to a Token System

Convert raw values into a three-tier token hierarchy. This is the most important step — do not skip primitives or jump straight to component tokens.

1. **Primitive tokens** — raw values, named by appearance.
   - Example: `color.blue.500 = #2F6FED`, `space.4 = 16px`, `radius.md = 8px`.
   - Numbering: lower = lighter / smaller, higher = darker / larger.
   - Hidden from end-designers in published libraries; used only as references.

2. **Semantic tokens** — meaning + purpose, alias primitives.
   - Example: `color.surface.brand = color.blue.500`, `color.text.default = color.neutral.900`, `space.inset.md = space.4`.
   - Group by function: `surface.*`, `text.*`, `border.*`, `interactive.*`, `feedback.success/warning/error/info`.

3. **Component tokens** — bind a semantic token to a specific component slot.
   - Example: `button.primary.background.default = color.interactive.primary.default`.
   - Only create when a component needs to diverge from a semantic default.

When the audit reveals near-duplicate values (e.g., `#2F6FEC` and `#2F6FED` used inconsistently), consolidate to a single primitive and flag the inconsistency in the output.

### Step 3 — Define Foundations

Document the non-component pillars:

- **Color** — primitives, semantic groups, theme modes (light/dark), contrast notes.
- **Typography** — type scale (e.g., Perfect Fourth ratio 1.333), roles (`Display`, `Title`, `Body`, `Caption`, `Code`) with size/line-height/weight/letter-spacing.
- **Spacing & Grid** — base unit, scale (e.g., 4, 8, 12, 16, 24, 32, 48, 64), grid columns, gutter, max width, breakpoints.
- **Elevation** — named depth levels (e.g., `elevation.0` through `elevation.5`) with shadow values. Avoid pure-black shadows; use a tinted neutral.
- **Iconography** — sizes (e.g., 16, 20, 24), style (outline / filled), stroke width, search-tag conventions.
- **Motion** (if observable) — durations, easings, common transitions.

### Step 4 — Identify Components (Atomic Design)

Walk the page and group repeated UI into the four levels:

- **Atoms** — irreducible: `Icon`, `Input`, `Label`, `Avatar`, `Tag`, `Divider`.
- **Molecules** — small clusters: `SearchField`, `MenuItem`, `FormField`, `Breadcrumb`.
- **Organisms** — composed regions: `Header`, `Footer`, `Card`, `Sidebar`, `DataTable`.
- **Patterns** — fixed arrangements: `EmptyState`, `Onboarding flow`, `Auth screen`.

For each component, capture:

- Anatomy (named parts).
- **Variants** — discrete states or shapes (e.g., `Button` → `primary | secondary | ghost`).
- **Component properties** — `boolean` (`hasIcon`), `instance swap` (`leadingIcon`), `text` (`label`), `variant` (`size = sm | md | lg`).
- Interactive states — `default`, `hover`, `focus`, `pressed`, `disabled`, `loading`.
- Accessibility notes — roles, keyboard support, contrast.
- Tokens consumed — list the component tokens it binds.

### Step 5 — Apply Naming Conventions

Use one structure consistently and call it out in the output:

- **Slash naming** for Figma assets: `Category / Subcategory / Property` → `Icon / 24 / Search`, `Button / Primary / Hover`.
- **Dot naming** for tokens: `color.surface.brand`, `space.inset.md`.
- **camelCase** for code-facing properties: `hasIcon`, `leadingIcon`.

Naming rules:

- Language-neutral (no slang, no idioms).
- No abbreviations (`background`, not `bg`).
- Consistent prefixes within a group (all background tokens start with `background.`).
- Brand-agnostic semantic names (`primary`, not `habitzBlue`).

### Step 6 — Document Each Element

For every token, foundation rule, and component, write:

- **What it is** — one-line definition.
- **When to use it** — concrete scenarios.
- **When not to use it** — common misuse.
- **Anatomy diagram** — text description if a visual isn't possible.
- **Code reference** — CSS variable name or framework class.

Write for someone who has never seen the element before. Avoid jargon; use analogies for complex mental models.

### Step 7 — Note Governance

Close with a short Processes section:

- How contributors propose changes.
- Who reviews additions.
- How the system versions (semantic versioning recommended).
- Cadence for retrospectives between design and engineering.

---

## Reference Knowledge

### Variables vs. Styles (Figma)

| Capability | Variables | Styles |
|---|---|---|
| Alias other tokens | Yes | No |
| Multiple modes (theming) | Yes | No |
| Scoping (restrict where used) | Yes | No |
| Code-syntax export | Yes | No |
| Color gradients | No | Yes |
| Composite values (multi-fill, multi-shadow) | No | Yes |

Default to **variables** for color, spacing, radius, and typography primitives. Use **styles** only for gradients and composite effects.

### Component Property Types

- **Boolean** — toggles a part on/off (`hasIcon: true`).
- **Instance swap** — substitutes a nested instance (`leadingIcon: Icon/24/Search`).
- **Text** — exposes a string for editing in the property panel.
- **Variant** — discrete enumerated state (`size: sm | md | lg`).

### Accessibility Defaults

- Target WCAG AA contrast (4.5:1 body text, 3:1 large text and UI components).
- Provide a visible focus ring on every interactive component.
- Tie iconography to text labels or `aria-label`.
- Test typography at 200% zoom.

### Theming via Modes

Themes are alternate value sets bound to the same semantic tokens. Create a `Light` mode and a `Dark` mode in one collection so `color.surface.default` resolves to different primitives without renaming anywhere downstream.

### Implementation Sequencing

1. Start in a **single source-of-truth file** (one Figma file or one tokens.json).
2. Publish primitives + semantics first; component tokens second; components last.
3. Split into specialized libraries (icons, mobile, web) only after the system is in real use.
4. Align naming with engineering before scaling.

---

## Output Template

Produce the design system as a single markdown file with this exact structure. Use the project name in the H1.

```markdown
# {Project} Design System

> Extracted from {source} on {date}. Target: {framework}. Theming: {modes}. Accessibility: {WCAG level}.

## 1. Principles
- {Principle name}: {one-line value statement} — {customer impact} — {example}

## 2. Foundations

### 2.1 Color
**Primitive tokens**
| Token | Value | Notes |
|---|---|---|
| color.neutral.0 | #FFFFFF | |
| ... | | |

**Semantic tokens**
| Token | Aliases | Usage |
|---|---|---|
| color.surface.default | color.neutral.0 | Page background |
| ... | | |

**Modes**: {Light, Dark, ...} with overrides table.

### 2.2 Typography
- Type scale ratio: {e.g., 1.250 Major Third}
- Roles: Display, Title, Body, Caption, Code
| Role | Size | Line-height | Weight | Letter-spacing |
|---|---|---|---|---|
| ... | | | | |

### 2.3 Spacing & Grid
- Base unit: {4px | 8px}
- Scale: {0, 1, 2, 3, 4, 6, 8, 12, 16, 24}
- Breakpoints: {sm, md, lg, xl}

### 2.4 Radius
| Token | Value |
|---|---|
| radius.sm | 4px |

### 2.5 Elevation
| Token | Shadow |
|---|---|
| elevation.1 | 0 1px 2px rgba(...) |

### 2.6 Iconography
- Sizes, style, stroke, naming, search tags.

### 2.7 Motion (if applicable)

## 3. Components
For each component:

### Component: {Name}
- **Level**: Atom | Molecule | Organism | Pattern
- **Anatomy**: {parts list}
- **Variants**: {table}
- **Properties**: {table of property name, type, options, default}
- **States**: default, hover, focus, pressed, disabled, loading
- **Tokens consumed**: {list}
- **Accessibility**: {role, keyboard, contrast}
- **When to use / When not to use**
- **Code reference**: {class or component name}

## 4. Naming Conventions
- Figma asset naming: {pattern}
- Token naming: {pattern}
- Code property naming: {pattern}
- Examples (good vs. bad)

## 5. Documentation Standards
- Voice, audience, required sections per component.

## 6. Processes
- Contribution workflow, review owners, versioning, retro cadence.

## 7. Audit Findings (Inconsistencies Found in Source)
- {List of duplicates, near-duplicates, off-grid spacing, contrast failures, etc.}
```

---

## Quality Bar Before Returning

Before declaring the design system complete, verify:

- [ ] Every color in the source page maps to a primitive **and** a semantic token.
- [ ] No magic numbers in component specs — everything resolves to a token.
- [ ] Every interactive component has all five states defined.
- [ ] Contrast verified against WCAG AA for all `text.*` on `surface.*` pairings.
- [ ] Naming is consistent within each tier (primitive, semantic, component).
- [ ] Inconsistencies in the source are surfaced in the **Audit Findings** section, not silently normalized.
- [ ] Output is reproducible: a designer could rebuild the Figma library and an engineer could generate CSS variables from it without further questions.
