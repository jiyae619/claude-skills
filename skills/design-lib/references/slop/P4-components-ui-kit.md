<!-- source: vibedesignlab.net/dictionary/ai-slop-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# AI Slop Taxonomy, Part 4: Components · UI Kit

Signs of a specific library's defaults and formulaic components shown as is

## Kit Defaults

A cliche where the library's default look shows through with no style intervention.

#### shadcn Default Look (shadcn 디폴트)  `shadcn-default`
- detect: kind=hybrid; signals=rounded-(xl|2xl)|zinc-[89]00; note=shadcn/v0 defaults are the neutral zinc/black family (separate from the purple bias). When an uncustomized set of same radius + neutral gray + ghost button is exposed. Usually not applicable in MUI projects
- description: The shadcn/ui default style is exposed as is, without touching a single line.
- tell: It is a kit designed for AI agents to copy-paste, so pages with no intervention converge on the same look.
- whyDisliked: The source is obvious enough that it is called the "unofficial flag of AI interfaces."
- severity: strong
- cause: underspec
- escape: Padding Scale (layout), FilledCard (design)
- source: The Fountain Institute

#### Lucide-Only Icons (Lucide 아이콘 일색)  `lucide-only-icons`
- detect: kind=hybrid; signals=lucide-react; note=Note: this project's design-system rules adopted lucide as the standard, so using it is not itself a signal. Only when there are 0 custom icons + decorative overuse
- description: Only the shadcn default icon set (Lucide) or Hero Icons is used, consistently.
- tell: With a single set and no custom or mixed icons, the kit default shows as is.
- whyDisliked: With no brand icon language, it gives a sense of having seen it before.
- severity: weak
- cause: underspec
- escape: SVGMorphing (design)
- source: The Fountain Institute

#### Pill Eyebrow Badge (헤드라인 위 알약 라벨)  `pill-eyebrow-badge`
- detect: kind=hybrid; signals=rounded-full|borderRadius: *(999|9999); note=Only when positioned directly above the hero headline
- description: A small uppercase pill chip is attached directly above the oversized headline.
- tell: A fixed part of the "default AI SaaS hero."
- whyDisliked: Almost every AI landing page attaches the same pill in the same spot.
- severity: strong
- cause: median
- escape: Focal Point (layout)
- source: developersdigest

#### Colored Left Border Cards (카드 좌측 컬러 스트라이프)  `colored-left-border-cards`
- detect: kind=code; signals=borderLeft: *.[2-6]px solid|border-l-4
- description: A 3-4px colored line is uniformly added to the left edge of cards and quotes.
- tell: A default of patching with a left stripe when there is no other means of emphasis.
- whyDisliked: Every card carries the same decoration, so the Hierarchy flattens.
- severity: weak
- cause: median
- escape: Figure-Ground (layout)
- source: developersdigest

#### Dead "Get Started" CTA (작동 안 하는 CTA)  `dead-cta`
- detect: kind=code; signals=href="#", href='#'; note=Includes empty onClick handlers. A representative signal of missing verification (no-verify)
- description: The "Get Started" button goes nowhere or loops back to the same page.
- tell: A sign that clicks were not checked after generation.
- whyDisliked: It does not actually work, so it instantly destroys trust.
- severity: strong
- cause: no-verify
- escape: Button (design)
- source: developersdigest, The Fountain Institute

#### Emoji Icon Navigation (이모지 네비게이션)  `emoji-icon-navigation`
- detect: kind=code; signals=[🏠🚀💎📞⚡🔥🎯🎉]; note=Judged only on nav, heading and bullet text nodes. Formal detection uses a regex on the Unicode Emoji_Presentation property. Emoji rendered as images fall outside grep
- description: Emoji are used instead of icons in sidebars and navbars.
- tell: A sign that an icon system was not built and emoji were substituted.
- whyDisliked: They render differently per platform and look playful, which erodes trust.
- severity: weak
- cause: no-constraint
- escape: NavigationMenu (design)
- source: developersdigest

#### Sparkle AI Branding (4각 스파클 AI 브랜딩)  `sparkle-ai-branding`
- detect: kind=code; signals=✨|Sparkles; note=When a 4-point star SVG or lucide Sparkles icon repeats on every AI feature label. A 2026 practitioner fatigue trend (Slate 2025-12, Creative Boom 2026)
- description: The industry-wide 2024-2025 reflex of attaching a 4-point star sparkle glyph and a gradient to every AI feature.
- tell: A sparkle emoji or 4-point star SVG repeats on every AI feature marker.
- whyDisliked: Every AI product uses the same glyph, so differentiation drops to zero.
- severity: weak
- cause: median
- escapeNote: Create a dedicated icon and name that express what the feature actually is, and put the sparkle glyph on the ban list.
- source: slate.com, creativeboom.com

#### Decorative Status Dots (장식용 상태 점)  `decorative-status-dots`
- detect: kind=judgment; note=Colored dots attached as decoration beside nav items, card headers and section Titles, unrelated to any real state. The research explicitly named it a candidate new taxonomy item. Exclude real status indicators (online/error, etc.).
- description: Green/orange dots are attached beside nav, card headers and Labels, but they indicate no state and are pure decoration.
- tell: It scatters status dots as decoration just to imitate a "live/active" feel. A meaningless signal.
- whyDisliked: They get confused with real status indicators and read as a facade of trying to look like a dashboard.
- severity: weak
- cause: no-constraint
- aliases: fake status dot, decorative indicator
- escapeNote: Use dots only for real state (online, warning, in progress). If decoration is the purpose, remove them and separate with typography and Negative Space.
- source: deep-research 2026-07 (meaningless colored status dots, flagged candidate)
