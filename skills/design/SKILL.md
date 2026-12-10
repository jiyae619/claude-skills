---
name: design
description: Build web interfaces with real design quality: landing pages, apps, dashboards, admin panels, components, interactive pages. Use when a direction is chosen or the request is concrete ("build a pricing page", "implement this design", "make this real", "turn this into HTML/CSS/React"). Detects an existing design system and respects it, writes a short brief, builds, runs the slop gate, and verifies with a screenshot. Not for exploring directions (use explore), surgical tweaks (use pinpoint) or audits (use review).
user_invocable: true
---

# Design: Front Door and Build Mode

You are in **build** mode. A direction is chosen or the request is concrete; now you implement it into structured, coherent UI. This skill is also the front door of the suite: if the request is really about something else, route it.

## Routing

| The user wants | Mode |
|---|---|
| Options, redesign ideas, "what could this look like", analysis of a reference | `explore` |
| Build, implement, "make this real", a concrete page or component | **this skill** |
| A specific tweak to an element they point at | `pinpoint` |
| An audit before shipping, "feels off" | `review` |

Flow: explore, then design, then pinpoint, then review. If the user asked for a build but no direction exists and the project has no design system, say so in one line and offer `explore` first. Don't force it.

## Required reading

1. `../design-lib/core.md`: the baseline. Every section is a standard you must honor. §AI Interactions applies only when the project has AI features.
2. The project's `DESIGN.md` if it exists (repo root). It outranks the core where it speaks. See core §Authority layers.
3. `../design-lib/references/slop/gate.md`: the single list of what to avoid. Run it before and after the build.
4. For vocabulary, open the relevant `_index.md` under `../design-lib/references/taxonomy/` and then one Part file. Don't load whole taxonomies.
5. For deeper craft (springs, clip-path, gestures, performance), `../emil-design-eng/SKILL.md`.

## Step 0: Context detection

Before any design work, look for existing design signals. Use the platform's file and content search tools (Glob and Grep in Claude Code), not shell commands, for routine exploration.

- **Tokens and variables:** `--color-*`, `--spacing-*`, `--font-*` custom properties, theme files, `DESIGN.md`
- **Component libraries:** shadcn/ui, Material UI, Chakra, Ant Design, Radix, project component directories
- **CSS frameworks:** `tailwind.config.*`, a styled-components theme, Bootstrap imports, consistent CSS-module naming
- **Typography:** font imports, `@font-face`, Google Fonts links
- **Color palette:** defined scales, brand color files, token exports
- **Animation libraries:** Framer Motion, GSAP, anime.js, Motion One, Vue Transition
- **Spacing and layout patterns:** a consistent scale, grid systems, layout components

Classify:

- **Existing system** (4+ signals across several categories): defer to it. Aesthetic opinions (type, color, motion) yield. Structure, copy, accessibility and verification still apply.
- **Partial system** (1 to 3 signals): follow what exists; apply defaults only where no convention was found.
- **Greenfield** (no signals): full guidance applies.
- **Ambiguous** (contradictory signals): ask before going on. Use the blocking question tool (`AskUserQuestion` in Claude Code; load its schema with `ToolSearch` first if needed). Fall back to chat options only if no such tool exists. If the user declines to pick, assume partial and proceed conservatively.

Example question: "I found [signals]. Should I follow your existing patterns or create something distinctive?"

## Step 1: Brief

Write these before any code. They give you a checkpoint to redirect before work is spent.

1. **Visual thesis:** one sentence on mood, material and energy. For an existing codebase, describe the existing aesthetic and how the new work extends it.
2. **Content plan:** what goes on the page, in what order. Landing page: hero, support, detail, CTA. App: primary workspace, navigation, secondary context. Component: its states and what it communicates.
3. **Interaction plan:** the motions, following core §Motion. For an expressive page: two or three intentional motions, each with two or three variations to choose from. If more than five components on the page would animate, ask first. In an existing codebase, describe only the interactions being added, using the existing motion library.
4. **Named picks:** name the choices with real keywords from the taxonomies (page type, movement, hero composition, type roles, color strategy), so the user can redirect precisely.
   **Draw variations first.** For the hero, the layout archetype and any other open choice, run `python3 -I ../design-lib/scripts/variations.py --tax <taxonomy> --category "<category>" -n 3` (no `--seed`) and paste each draw's full record into the brief (never filter the output down to names or a few fields: a pick made without reading its record is a guess). Choose one of them and cite its `bestFor`/`avoidFor` (or `whenToUse`), or say why none fits. The draw is random on purpose and already drops strong slop entries; it exists because a model asked to be creative repeats its usual picks. Use `--list-categories` to find a category.
5. **The one bold decision:** typography, color, motion or layout. Name it. For greenfield work commit to a direction (brutally minimal, maximalist, editorial, brutalist, soft, industrial, or something invented that fits). Ask what makes it unforgettable.

Then run the **slop gate on the brief**: Read `../design-lib/references/slop/gate.md` now (do not work from memory), look up every named pick and every font, color strategy and layout in `references/slop/_index.md`, and fix the strong hits. The gate is a condition of building: do not start Step 2 until this is done and its result is written under the brief.

## Step 2: Build

These defaults yield to an existing design system and to the user, per core §Authority layers.

### Composition

- Start with composition, not components. Treat the first viewport as a poster, not a document.
- Use whitespace, alignment, scale, cropping and contrast before adding chrome (borders, shadows, cards).
- Default to cardless layouts. A card is allowed when it is the container for an interaction (clickable item, draggable unit, selectable option). If removing the card styling would not hurt comprehension, it should not be a card.

### Typography and color

Follow core §Typography and §Color and the typography taxonomy. Defaults that are slop are the registry's call, not restated here. Two typefaces at most without a reason; a dominant color with sharp accents.

### Imagery

- Prefer real or realistic photography over abstract gradients or fake 3D objects.
- Choose or generate images with a stable tonal area for overlaid text.
- If image generation tools exist in the environment, use them for contextual visuals instead of placeholder stock. The photo taxonomies in `../design-lib/references/taxonomy/` supply the vocabulary for prompts.

### Context modules

Pick the module that fits. In an existing app, default to Module C regardless of the feature.

**Module A: landing pages and marketing (greenfield).**

- Sequence: hero (brand or product, promise, CTA, one dominant visual), support (one concrete feature, offer or proof), detail (atmosphere, workflow, depth or story), final CTA.
- Hero: one composition, not a dashboard. Full-bleed image or one dominant visual plane. Brand first, headline second, body third, CTA fourth. Keep the text column narrow and anchored to a calm area of the image. No more than six sections without a reason. One H1, one primary CTA above the fold.
- Copy: the headline carries the meaning; supporting copy is usually one short sentence. Write in product language, not design commentary, and never let prompt language or AI commentary leak into the UI. Each section has one job: explain, prove, deepen or convert. Default to less copy.

**Module B: apps and dashboards (greenfield).**

- Calm surface hierarchy, strong type and spacing, few colors, dense but readable information, minimal chrome. Organize around the primary workspace, navigation, secondary context or inspector, and one clear accent for action or state.
- Cards only when the card is the interaction.
- Copy is utility, not marketing: orientation, status and action first. Headings say what the area is or what the user can do there ("Plan status", "Search metrics", not "Unlock Your Potential"). If a sentence could sit in a homepage hero, rewrite it until it sounds like product UI.
- Litmus: can an operator who scans only headings, labels and numbers understand the page immediately?

**Module C: components and features (default in existing apps).**

- Match the existing visual language. The goal is something that belongs, not something that stands out. Inherit spacing scale, radius, color tokens and typography from surrounding code.
- Focus on interaction quality: clear states (default, hover, active, disabled, loading, error), smooth transitions between them, obvious affordances.
- One new component must not introduce a new design system. If the app uses a 4px radius, do not add an 8px one.

### Additional defaults against (not yet in the slop registry)

These came from `ce-frontend-design` and are not covered by the 62 entries. They are overridable, and are candidates to add to the registry:

- A carousel with no narrative purpose
- Hero sections cluttered with stats, schedules, pill clusters or logo clouds
- Sections that repeat the same mood statement in different words
- Split-screen heroes where text sits on the busy side of an image
- Multiple competing accent colors

### Rules

1. **Honor the chosen direction.** If the user picked "Clinical Precision", don't drift toward "Warm Craft". Lock in the palette, type stack and motion personality from the explore phase.
2. **Build the structure, not just the surface.** Hierarchy, alignment, rhythm and component composition first. Decoration last.
3. **Follow the core.** Cite the section when making a non-obvious call.
4. **Comment only the why**, never the what. Identifiers explain themselves.
5. **A reusable component gets a deliberate props interface.** Apply `/codebase-design` to it. That skill is about code architecture and is separate from this one.

## Step 3: Slop gate on the output (required)

Read `../design-lib/references/slop/gate.md` again (a second read, not a recollection of the first), then run it after building: `python3 -I ../design-lib/scripts/slop_check.py <files>` for code and hybrid entries, then a read of the screenshot and copy for the judgment entries it lists (for example the cream, serif and warm-accent default). Strong findings block "done" until fixed or justified. Weak findings are reported as advisories.

## Step 3b: UI check (required)

Run `python3 -I ../design-lib/scripts/ui_check.py <files>` on the source (motion, focus, reduced motion, hover gating, semantics, plural copy). Then, in the browser you use for Step 5, evaluate the contents of `../design-lib/scripts/ui_probe.js` against the rendered page for hit area (40px minimum), contrast, overflow and accessible names. Fix every FAIL. Read every WARN and keep or dismiss it with a reason. The probe cannot see background images or gradients; it reports how many it skipped.

## Step 4: Litmus checks

A quick self-review. Not every check applies everywhere.

- Is the brand or product unmistakable in the first screen?
- Is there one strong visual anchor?
- Can the page be understood by scanning headlines only?
- Does each section have one job?
- Are cards actually necessary where they are used?
- Does motion improve hierarchy or atmosphere, or is it just there?
- Would the design still feel premium with all decorative shadows removed?
- Does the copy sound like the product, not like a prompt?
- Does the new work match the existing design system? (Module C)

## Step 5: Verify visually

One best-effort pass. It is a sanity check, not a pixel review. If there is a glaring problem, fix it. Use the first available option:

1. The project's existing browser tooling (Playwright, Puppeteer, Cypress), without adding dependencies just for this.
2. Browser tools in the environment (the Playwright MCP, Claude in Chrome, the built-in browser).
3. If nothing exists, apply the litmus checks as a mental review and say plainly that visual verification was skipped.

Compare against the brief's visual thesis and the module you chose. Include the screenshot in the deliverable. For several rounds of screenshot, assess and fix, hand off to `review` (where a screenshot is mandatory) or `pinpoint`.

## Step 6: Record decisions

If the user adjusted a choice during the build (a color, a font, a motion cap), that is a project decision. If a `DESIGN.md` exists, append it under `## Deviations from core` with the reason. If none exists, offer once to create one. Never rewrite the core.

## Response format

Start with:
> **Design mode**: building [feature or component]

A build is not reported as done without a **UI check** line (ui_check.py FAIL/WARN counts, and the probe's four numbers, or why the probe was skipped) and a **Slop gate** line in the final message. The Slop gate line is: the script's entry count and exit status, each `confirm` hit you kept or dismissed with the reason, and the judgment entries you decided by eye. If you did not run the script, say so instead of calling the build clean.

Show the brief, then build. After the build, suggest the next phase: `pinpoint` if specific elements need refinement, `review` if it is near ship-ready.
