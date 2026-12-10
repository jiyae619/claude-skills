---
name: review
description: Pre-ship audit of UI code for typography, surfaces, motion, performance, accessibility, and AI-slop. Renders the page first (Playwright screenshot), greps for known foot-guns (CSS scope mismatches, vertical-align traps, grid+inline children, loose-list `<p>` orphaning, missing prefers-reduced-motion), then produces an editable preview HTML. After fixes are applied, runs a regression screenshot pass. Use when code "feels off" or before shipping. Not for ideation (use explore) or editing (use pinpoint). Triggers on "review this", "audit this", "is this ready to ship", "feels off — what's wrong", "polish before shipping".
user_invocable: true
---

# Review — Pre-Ship Audit

Comprehensive audit on the specified file or component. **Default deliverable is a standalone editable preview HTML** (cards per finding with checkboxes + textareas + JSON output) — not a chat-side markdown table. The user picks which fixes to apply, edits suggested code inline, and pastes JSON back; the agent (or `pinpoint`) then applies the approved set.

## Required reading

Read `../design-lib/core.md` (and the project's `DESIGN.md`, so declared deviations are not flagged; undeclared ones are) first — every section becomes a verification checklist for this audit. Then Read the target file(s).

For a deeper craft pass (motion edge cases, clip-path use, gesture interactions, performance), also Read `../emil-design-eng/SKILL.md`.

## Process

**Code review without a screenshot is malpractice for visual UI.** Most "feels off" bugs are runtime-rendering bugs — CSS scope mismatches, vertical-align quirks, grid-parent + inline-children collisions, react-markdown's loose-list interactions. They are invisible from reading source. Always render before reviewing.

### 1. **Read** the target file(s) — JSX/TSX + the CSS rules that match its classNames.

### 2. **Render the page and screenshot it.** (Mandatory.)

If the project has a running dev server:
- Use `mcp__playwright__playwright_navigate` to load the live URL (e.g. `http://localhost:3001/projects/X`).
- Use `mcp__playwright__playwright_screenshot` to capture a full-page screenshot.
- Use `mcp__playwright__playwright_get_visible_text` if you also need the rendered text content.

If Playwright MCP isn't available, ask the user for a screenshot or tell them to share one. **Do not proceed without seeing the rendered output.** The categories that depend on rendered visuals (Layout, Spacing, Typography, Surfaces, Motion-press-state) cannot be audited from code alone.

### 3. **State the rendering context** before any findings. Open the review with a short preamble:

> *Audited page: `<route>`. Wraps in `.<page>-root`. Selectors scoped to `.<other>-root .*` will NOT match (name the classes that therefore render unstyled on this page).*

This forces the auditor to walk the wrapper-class chain. Most cross-page CSS bugs surface during this step. A concrete example is in `references/project-footguns.local.md`, if present.

### 4. **Pre-audit pattern grep — known foot-guns.** Run these greps on the target file's CSS + JSX before going findings-deep. Each pattern is a bug class that has regressed before. If the audit doesn't explicitly clear every one of them, the review is incomplete. Project-specific variants live in `references/project-footguns.local.md`, if present.

- `transition: all` → spec'd properties only.
- **vertical-align trap.** `vertical-align: top|middle|bottom` → flag if parent is flex/inline. Usually wrong: small unit text floats to the top of the line box next to large serif numbers, especially with a serif + mono mix.
- **Grid parent + inline-markdown children.** `display: grid` on an element whose children come from markdown (`<li>`, `<p>`, any markdown-component target such as react-markdown output) → flag. Text nodes + inline elements (`<em>`, `<strong>`) each become grid items and wrap into wrong cells. Wrap children in a single `<span>` or `<div>`.
- `width` / `height` animation in a `transition` declaration → swap for `transform: scale(...)`.
- **CSS scope mismatch.** `.X-root .Y` selector where `.Y` is a className used by a component → grep the JSX for every wrapper class that renders `.Y`. If any wrapper isn't `.X-root`, the styles won't apply on that page. Symptom: styled on one page, raw on another. Caught by step 3 plus this grep.
- **Loose-list orphan.** A custom `li` renderer that wraps children in a `<span>` inside a loose `<ol>` / `<ul>`: the `<p>` children inherit the body paragraph margin and visually orphan from the list marker. Confirm in the screenshot.
- `list-style: none` on an `<ol>` → numbering is silently dropped unless a `counter` is set up.
- **Reduced motion missing.** Animations using `@keyframes` (especially infinite ones) with no matching `@media (prefers-reduced-motion: reduce)` override.
- `:hover` declarations not wrapped in `@media (hover: hover)`.

### 5. **Audit** against each `design-lib/core.md` section as a checklist, using the screenshot as the source of truth:
   - **Principles** — one bold decision, complexity matches ambition; run `../design-lib/references/slop/gate.md` (`python3 -I ../design-lib/scripts/slop_check.py <files>` on the code, judgment entries on the screenshot) and report strong findings first
   - **Color** — specific hex values; layered transparency for atmosphere
   - **Typography** — smoothing, `text-wrap: balance/pretty`, tabular-nums, no generic system fonts unless intentional
   - **Spacing** — concentric radius, optical alignment, 40×40 hit areas, consistent rhythm
   - **Surfaces** — shadows over borders, image outlines, atmospheric backgrounds
   - **Motion** — no `transition: all`; split/staggered enters (about 100ms for a few hero chunks, 30-80ms in lists); exits shorter, smaller and softer; `scale(0.95)` not `scale(0)`; easing from the core tokens (never `ease-in`); everything under 300ms; no keyboard-initiated animation; more than 5 animated components on a page needs the user's OK; `prefers-reduced-motion`; hover gated `@media (hover: hover)`; `scale(0.97)` on `:active` (range 0.95-0.98); origin-aware popovers; GPU-only properties; `will-change` sparingly
   - **Iconography** — library matches vibe; consistent stroke/weight
   - **Accessibility** — semantic HTML, ARIA where needed, keyboard nav, visible focus, WCAG-AA contrast, screen-reader content order. Run `python3 -I ../design-lib/scripts/ui_check.py <files>` and evaluate `../design-lib/scripts/ui_probe.js` on the rendered page (hit area, contrast, overflow, accessible names) before judging by eye
   - **AI Interactions** *(if AI features present)* — AI-generated content labeled; provenance/citations; confidence communicated; streaming for >2s generation; suggestions are proposals (accept/reject/edit/regenerate); diffs on rewrites; refusals/errors explained; hallucination guards on factual extraction; touchpoint matches task (forms vs chat vs commands)

### 6. **Only flag actual issues found.** No theoretical concerns.

### 7. **Write findings to a standalone preview HTML** (see Output below). Include the rendered screenshot as part of each card's "Current" pane where relevant, alongside the inline-HTML mockup.

### 8. **After applying fixes — mandatory regression pass.**

Each batch of approved fixes can introduce new bugs (for example, a list fix that orphans a numbered marker, or a heading fix that makes an inline `<em>` overlap; see `references/project-footguns.local.md`, if present). When the user pastes back approved JSON and the agent applies the changes:

1. Re-render the page with Playwright.
2. Capture a fresh screenshot.
3. **Compare against the pre-fix screenshot.** Any visual change beyond the approved set is a regression.
4. If a regression is detected, append a short "Post-fix regressions" appendix to the original review HTML (or a separate `<target>-regressions.html`) and tell the user.

Don't declare "done" without the post-fix screenshot in hand.

## Output — editable HTML preview with **visual** mockups (default)

The deliverable is a self-contained HTML file the user opens in a browser. Each finding card renders the **actual visual** of the current state and the proposed fix as inline HTML — not code snippets. The user ticks which fixes to apply, adds optional notes if they want something different, and pastes a JSON blob back when ready.

**Code is the language of the patch, not the language of the review.** The reviewer's job is to make the user *see* the issue and *see* the fix. Save the code for `pinpoint` to write after the user picks.

### Where to save the file

Follow the user's global HTML-location rule (their `CLAUDE.md`):

- **Default:** their HTML archive folder (outside any repo).
- **If the user says to keep it in the project:** `<project-root>/html-previews/<target>-review.html`.
- **If no such rule exists:** use `<project-root>/html-previews/`.

Tell the user to open it with `open <path>` (or `file://`). If a dev server already serves the chosen folder, give that URL instead.

Filename pattern: `<component-or-page>-review.html` (e.g. `dashboard-review.html`).

### Required HTML structure

Self-contained — no external CSS/JS dependencies. One `<style>` block, one `<script>` block at the bottom.

**Header:**
- Page title (`<h1>`) — e.g. "Stylemax — pre-ship review".
- One-line lede explaining how to use the page.
- **Rendering-context block** — a short panel naming the audited route, the wrapper class chain, and any selectors that won't apply on this page (cross-page CSS-scope check). Catches Bug-1-class scope mismatches before any finding card.
- Stats strip: total issues / quick fixes / architectural.
- Filter chips by category (Layout / Motion / Bullets / Spacing / A11y / Typography / Iconography / AI / Color / Surfaces / Principles). Plus an "All" chip.

**One card per finding:**
- ID badge (F01, F02, …) in accent color.
- Category badge (color-coded — see palette below).
- Severity badge — `Quick fix` (green) or `Architectural` (red).
- Title (one short sentence stating the issue).
- Location: `file:line-range` in mono.
- **Two-pane visual side-by-side** in `<div class="viz-row">`:
  - `.viz.viz-before` (left, red left-border): the **current** broken/incorrect state. Prefer an actual screenshot crop of the rendered page (from the Playwright capture in step 2). Fall back to an inline-HTML mockup when a screenshot would be unclear (e.g. behavioral / motion-only issues).
  - `.viz.viz-after` (right, green left-border): inline HTML rendering the **proposed** fix.
  - For purely behavioral issues that have no clean visual (e.g. `transition: all`, missing `prefers-reduced-motion`, hover-gating, ARIA live regions), use the `.vbeh` pattern: a single row of `[emoji icon] [one-sentence explanation]`. Don't fake a visual just to fill the slot.
- **Why:** one paragraph citing the relevant `design-lib/core.md` rule.
- **Apply this fix** checkbox (default: checked). Unchecking dims the whole card.
- Optional **notes** text input (single-line, slim) — for the user to scribble "do it but with different copy" / "skip on mobile" / etc. Goes into JSON output, agent reads on paste-back.

**Sticky action bar at the bottom:**
- `Copy edited JSON` (primary button, dark) — copies all card state to clipboard.
- `Download as file` — saves `<target>-review-picks.json`.
- `Check all` / `Uncheck all` ghost buttons.
- Toast region for feedback.

**Live JSON preview** in a `<details>` block at the very bottom — `<pre>` on dark background, updates as the user interacts.

### JSON output shape

```json
{
  "F01": {
    "category": "bullets",
    "severity": "arch",
    "title": "…",
    "apply": true,
    "notes": "…optional user note…"
  },
  "F02": { … }
}
```

The suggested *implementation* (the actual code change) lives only in the agent's audit-time reasoning — not in the JSON. When the user pastes the JSON back, the agent re-derives the code from the original audit + any user notes. This keeps the review card focused on the visual outcome.

### Category color palette

| Category | Background tint | Text color |
|---|---|---|
| layout | `rgba(67, 97, 238, 0.1)` | `#4361ee` |
| motion | `rgba(220, 38, 38, 0.08)` | `#dc2626` |
| bullets | `rgba(245, 158, 11, 0.12)` | `#b45309` |
| spacing | `rgba(16, 185, 129, 0.1)` | `#047857` |
| a11y | `rgba(168, 85, 247, 0.12)` | `#7c3aed` |
| ai | `rgba(236, 72, 153, 0.12)` | `#be185d` |
| typography | `rgba(75, 85, 99, 0.12)` | `#374151` |
| iconography | `rgba(20, 184, 166, 0.1)` | `#0d9488` |
| color | `rgba(99, 102, 241, 0.12)` | `#4f46e5` |
| surfaces | `rgba(234, 88, 12, 0.12)` | `#c2410c` |
| principles | `rgba(100, 116, 139, 0.12)` | `#475569` |

### Visual mockup techniques

Build the `before` / `after` previews using only inline HTML + scoped CSS — no images, no external assets. Common patterns the existing reference HTML uses:

- **Layout wireframes** — `<div class="mock-layout">` with dashed-border row blocks labeled in monospace. Use red-tinted dashed blocks for the broken layout, blue/green for the fixed one.
- **Live chip / button samples** — `<button class="mock-chip">` rendered at actual size with the actual color tokens, so the user sees the real hit area / contrast / press state.
- **List rendering** — `<ul class="mock-list mock-list-bullet">` vs `<ol class="mock-list mock-list-numbered">` to show ordered vs unordered intent.
- **Concentric radius** — nested `<div>` mockup with outer `mock-radius-card` and inner `mock-radius-inner` showing the radius mismatch.
- **Contrast / typography** — actual text rendered at the actual color/size, with a small annotation line below in mono.
- **Component cards** — for AI labels / outfit cards / receipt cards, render a faithful miniature of the component with and without the label / action / etc.
- **Press / state demos** — render the same element twice side-by-side, one with `transform: scale(0.97)`, with an arrow between them.
- **Behavioral fallback** — `<div class="vbeh"><span class="vbeh-icon">⚠️</span><span>one sentence</span></div>` when no clean visual exists.

Below every mockup, add a one-line monospace annotation explaining what the visual demonstrates (e.g. *"~24px tall · dashed = current hit area"* / *"40px tall · WCAG-friendly"*). The annotation is critical when the visual difference is subtle.

### Reference implementation

If a previous `*-review.html` exists in the project or in the user's HTML archive, copy that file's structure verbatim (header, card markup, mock-* CSS utilities, action bar, JSON collect/copy script) and swap in the new findings array. They were built with this exact pattern.

If none exists, build from the structure above. If `references/project-footguns.local.md` exists, it lists known reference files to read for the structural template and the `mock-*` helper classes.

### Closing line in chat

After writing the file, send a single short message to the user:

> Saved at `<full path>` (open with `open <path>`, or the dev-server URL if one serves that folder).
> **N issues found** — Y quick fixes, Z architectural.
> Edit any suggestions inline, then hit **Copy edited JSON** and paste back.

Optionally call out the top 2–3 priority fixes in a one-paragraph summary. **Do not** dump the full markdown table in chat — the HTML is the deliverable.

## Fallback: inline markdown table

Only use the chat-side table when:
- The user explicitly says "in chat", "no HTML", or "markdown only", OR
- The environment has no writable filesystem path (ephemeral sandbox).

| Issue | Location | Before | After | Why |
|---|---|---|---|---|
| … | line:col | `current code` | `suggested code` | reasoning |

End with: **X issues found** — Y quick fixes, Z architectural.

## What this skill does NOT do

- Does not edit source files during the audit. Suggestions only — the user (or `pinpoint`) applies them after reviewing the HTML.
  - *Exception:* after the user pastes back approved JSON and the agent applies fixes, the skill **does** run the post-fix regression pass (step 8) to catch fixes that introduced new bugs.
- Does not redesign. If the structure is wrong, flag it as architectural and describe the recommended shape; let the user decide whether to commit.
- Does not lint syntax or run tests. Audits are against `design-lib/core.md` craft rules, not correctness.
- Does **not** ship without a rendered screenshot, including when Playwright MCP can't reach the page (no dev server, route 404, framing blocked): ask the user for one first (step 2).

## Failure modes this skill must guard against

The foot-guns in step 4 (CSS scope mismatch, vertical-align trap, grid parent + inline-markdown children, loose-list orphan, missing reduced motion) are bug classes that code-only review has historically missed. Each one earns the step 4 grep and the step 8 post-fix regression screenshot. A review that doesn't explicitly clear them is incomplete.
