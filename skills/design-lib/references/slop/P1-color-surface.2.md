<!-- source: vibedesignlab.net/dictionary/ai-slop-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# AI Slop Taxonomy, Part 1: Color · Surface

The AI signatures that show first in color, gradients and materials

## Surface & Theme

Surface treatments such as translucent glass and always-on dark mode becoming defaults.

#### Glassmorphism Default (글래스모피즘 디폴트)  `glassmorphism-default`
- detect: kind=code; signals=backdrop-filter: *blur|backdropFilter; note=With Apple Liquid Glass (2025) adopted, selective use is legitimate. It is slop only when applied across all surfaces indiscriminately (Creative Boom 2026 fatigue trend #3)
- description: Frosted-glass translucent cards are laid down as the default with no context.
- tell: A 2022 trend that hardened into an LLM default, applied automatically with no judgment about readability or context.
- whyDisliked: It breaks text contrast, is heavy on low-end devices, and gives a sense that the trend has passed.
- severity: weak
- cause: no-constraint
- escape: Swiss / Editorial (design), OutlinedCard (design)
- source: developersdigest

#### Permanent Dark Mode (상시 다크모드)  `permanent-dark-mode`
- detect: kind=judgment; note=Dark itself is legitimate. The signal is the absence of a light alternative or system integration (prefers-color-scheme, toggle)
- description: An always-on dark theme with no toggle, topped with mid-gray body text and uppercase Labels.
- tell: A default meant to "look techy," with no sign that a light alternative was built.
- whyDisliked: Forced dark hurts long-form readability and takes away choice.
- severity: weak
- cause: median
- escape: DarkModeTransition (design)
- source: developersdigest, r/ClaudeAI

#### Low-Contrast Body (저대비 본문)  `low-contrast-body`
- detect: kind=hybrid; signals=color: *(#6b7280|#9ca3af|#71717a|#64748b); note=The definitive judgment is a computed body-to-background contrast below 4.5:1. grep goes only as far as detecting mid-gray hex candidates
- description: In a dark theme, body text is set in a mid-gray that fails WCAG AA.
- tell: A sign that lightness was lowered for aesthetics and the accessibility check was skipped.
- whyDisliked: It is actually hard to read and excludes users, and it is obvious that no check was done.
- severity: strong
- cause: no-verify
- escape: Weight Contrast (layout)
- source: developersdigest

#### Ubiquitous Soft Shadow (무차별 소프트 섀도)  `ubiquitous-soft-shadow`
- detect: kind=code; signals=box-shadow:[^;]*rgba, shadow-(sm|md|lg|xl); note=The low-opacity gray drop shadows of shadcn/Tailwind (shadow-lg etc.) applied indiscriminately to every card and button. Where everywhere-glow is colored emission, this is an achromatic soft shadow. Exclude a deliberate single elevation system.
- description: The same low-opacity gray drop shadow is laid on every card, button and input, so there is no elevation Hierarchy.
- tell: Framework default shadows such as shadow-lg are left as they are, with no distinction between elements.
- whyDisliked: The distinction between floating and attached vanishes, and the screen turns muddy.
- severity: weak
- cause: median
- aliases: shadow-lg everywhere, default drop shadow
- escapeNote: Define elevation as 2-3 tier tokens and use it only to match meaning (modal > card > flat). Separate most surfaces with borders/Negative Space instead of shadows.
- source: deep-research 2026-07 (low-opacity subtle box shadows)
