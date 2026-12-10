<!-- source: vibedesignlab.net/dictionary/ai-slop-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# AI Slop Taxonomy, Part 3: Layout · Structure

Signs that the page skeleton and section order all become siblings

## Page Skeleton

A cliche of hero and section order converging into a formula.

#### Centered Hero (가운데 정렬 히어로)  `centered-hero-default`
- detect: kind=hybrid; signals=textAlign[^,}]{0,20}center, text-center; note=A centered + badge + headline + sub + CTA pair vertical stack is judged by reading the code. A strong signal when combined with the AI signature set (Inter + indigo + 3 cards)
- description: A large sans-serif headline is centered, with a subtitle and two buttons below it.
- tell: The default hero composition that AI converges on most often.
- whyDisliked: It has no gaze guidance or tension, and all landing pages look the same.
- severity: strong
- cause: median
- escape: Asymmetric Balance (layout), Asymmetric Split (design)
- source: developersdigest, AXE-WEB

#### Fixed Section Stack (정형 섹션 순서)  `fixed-section-stack`
- detect: kind=judgment; note=Check the sibling order Hero→Features→Testimonials→Pricing→CTA against the page component order
- description: It stacks the fixed order of hero → 3 feature cards → testimonials → pricing table → footer as is.
- tell: Every AI page follows the same sibling order.
- whyDisliked: With no sign of weighing content priority, it reads as the template itself.
- severity: strong
- cause: median
- escape: Hierarchical Grid (layout), Sectioned Stack (layout)
- source: AXE-WEB, dev.to

#### Icon-Top 3 Feature Cards (아이콘 상단 3열 피처 카드)  `icon-top-three-cards`
- detect: kind=hybrid; signals=grid-cols-3; note=When exactly 3 identical-structure cards (icon on top + title + description) repeat. The 3-column grid itself is legitimate
- description: Three identical cards repeat top icon + title + description.
- tell: The core block of the formulaic sequence and the layout version of the "rule of three."
- whyDisliked: The three are always equal, so you cannot tell what is important.
- severity: strong
- cause: median
- escape: Bento Grid (layout), Asymmetric Balance (layout)
- source: developersdigest

#### Numbered 1-2-3 Steps (1-2-3 단계 레이아웃)  `numbered-steps`
- detect: kind=judgment; note=Judge whether 1-2-3 numbering is laid over description rather than an actual procedure
- description: A progress block numbered "1, 2, 3" goes into nearly every page.
- tell: A default narrative frame that splits explanation into steps.
- whyDisliked: Even though it is not an actual procedure, it borrows only the form and reads as schematic.
- severity: weak
- cause: median
- escape: Steps (design)
- source: developersdigest

#### Canned SaaS Skeleton (SaaS 통짜 골격)  `canned-saas-skeleton`
- detect: kind=judgment; note=A full-page SaaS skeleton: if the order badge→H1→subtext→2 CTAs→logo strip→3 feature cards→social proof→pricing table (middle plan highlighted)→FAQ accordion→footer is reproduced wholesale, it is a candidate. If fixed-section-stack means "same order," this is "wholesale cloning of the SaaS template."
- description: A landing skeleton running badge+H1 hero → logo strip → 3 feature cards → pricing table → FAQ repeats wholesale.
- tell: It pulls out the most common SaaS landing template as is, untouched. There is no product-specific narrative.
- whyDisliked: Thousands of AI-generated landings share the same skeleton, so the first scroll becomes "this again."
- severity: strong
- cause: median
- aliases: SaaS template skeleton, hero-logos-features-pricing-faq
- escapeNote: Reorder the sections around the product's core proof (demo, numbers, before/after). Replace the template order with content priority.
- source: deep-research 2026-07 (canonical full-page SaaS structure)

## Grid & Sizing

A cliche that erases priority in grid choice and size handling.

#### Bento Grid Overuse (벤토 그리드 남용)  `bento-overuse`
- detect: kind=judgment; note=Item kept (2026 verification: perceived as a fatigue cliche while still in sustained heavy use). Slop only when cell size carries no priority. Judged by absence of intent, not by aesthetics (Creative Boom 2026)
- description: A grid of rounded cells of varying sizes is used as the default layout with no context.
- tell: Overused by AI products like Perplexity and Suno, it became a signature of AI products.
- whyDisliked: If cell size carries no priority, it reads as mere trend imitation.
- severity: weak
- cause: no-constraint
- escape: Bento Grid (layout), Hierarchical Grid (layout)
- source: Landdding, openads

#### Uniform Rounding & Sizing (균일 라운드·사이즈)  `uniform-rounding-sizing`
- detect: kind=hybrid; signals=borderRadius; note=Count the radius value distribution and flag if a single value is 90%+. Promote when combined with absence of size Hierarchy
- description: The same 16px radius, the same padding and the same card height cover the screen.
- tell: It creates visual flatness instead of Hierarchy, giving the impression that "no decision was made."
- whyDisliked: Every element is equal, so the eye has nowhere to stop.
- severity: weak
- cause: no-constraint
- escape: Scale Contrast (layout), Spatial Grouping (layout)
- source: developersdigest

#### Excessive Card Nesting (과도한 카드 중첩)  `excessive-card-nesting`
- detect: kind=hybrid; signals=(Card|Paper)[^/]{0,200}(Card|Paper); note=Flag when a border or boxShadow+borderRadius ancestor chain reaches 3 or more levels. 2 levels can be legitimate grouping. An anti-pattern from before AI, so it is a frequency signal, not an exclusive one (the M3 and Mews design systems define nested outlined cards as an anti-pattern)
- description: Cards inside cards, then another card inside. With 3-4 levels of nesting everything sits in a box, so nothing looks important.
- tell: Containers with borders and shadows nest 3 or more levels deep and Hierarchy vanishes.
- whyDisliked: Packaging, not grouping, becomes the goal, and the information Hierarchy dies.
- severity: weak
- cause: no-constraint
- escape: Spatial Grouping (layout), Macro/Micro Whitespace (layout)
- source: thefountaininstitute.com, m3.material.io

#### Stat Banner Row (지표 배너 행)  `stat-banner-row`
- detect: kind=hybrid; signals=[0-9]+[KM][+]|99%|24/7; note=When 4 metrics are laid in a row with no source or period context
- description: Numeric metrics such as "10k+ users" and "99.9% uptime" are lined up horizontally.
- tell: A formulaic block that patches over trust with numbers.
- whyDisliked: Numbers without context raise doubts about authenticity and read as a cliche.
- severity: weak
- cause: median
- escape: Statistic (design)
- source: developersdigest

#### Over-Rounded Corners (과도한 라운드 모서리)  `over-rounded-corners`
- detect: kind=code; signals=border-radius: *(2[4-9]|[3-9][0-9])px, rounded-(2xl|3xl); note=A radius of 24px+ on small elements (buttons, badges, inputs, small cards). Where uniform-rounding-sizing means "all the same radius," this means "a radius too large for the element size." Exclude deliberate rounding on large containers and pill buttons.
- description: Even small buttons, badges and inputs are rounded with a large radius of 24px or more, making them blunt like water drops.
- tell: Tailwind/shadcn's large rounded defaults are left as they are, so everything looks puffed up regardless of element size.
- whyDisliked: Hierarchy and precision vanish, giving a toy-like impression. There is no radius tuning by element size.
- severity: weak
- cause: median
- aliases: rounded-3xl everything, blobby corners
- escapeNote: Scale the radius in proportion to element size. Use 4-8px for small elements and a large radius only for large containers. Define the radius as scale tokens.
- source: deep-research 2026-07 (24px+ radius on small elements)
