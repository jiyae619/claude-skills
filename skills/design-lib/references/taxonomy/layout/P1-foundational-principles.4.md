<!-- source: vibedesignlab.net/dictionary/layout-taxonomy v0.4, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Layout Taxonomy, Part 1: Foundational Principles

The grammar of layout that applies regardless of tool or screen

## Space, Whitespace & Rhythm

Rules that tune breathing room and density through whitespace and spacing. They shape the impression of the layout.

#### Macro/Micro Whitespace (거시·미시 여백)  `macro-micro-whitespace`
- maturity: foundational
- evidence: standard
- description: A system that treats large whitespace between blocks (macro) and small whitespace inside elements (micro) with different units. Using one value for all spacing blurs group boundaries, but separating macro and micro keeps breathing room and hierarchy alive together. It is used for a premium impression and highly readable content.
- bestFor: Premium impression, highly readable content
- build: margin (macro), padding (micro), spacing tokens
- goodWith: Negative Space, Spatial Grouping
- reflow: Stack
- avoidFor: Ultra-dense data grids that use spacing in only one unit
- relatedComponents: Space, Container, Separator / Divider

#### Margin & Gutter (마진·거터)  `margin-gutter`
- maturity: foundational
- evidence: standard
- description: A basic setting that defines the margin around the content and the gutter between columns separately. Lumping them into one value confuses edge spacing with column spacing, but separating them keeps the grid's rhythm steady. It is used as the foundational setting for every grid-based layout.
- bestFor: Default setting for every grid-based layout
- promptExample: Outer margin 80px, gutter 24px
- build: gap (gutter), padding (margin), max-width
- goodWith: Column Grid, 12-Column System
- reflow: Reflow-Heavy
- avoidFor: Full-bleed media that fills to the screen edge with no margin
- relatedComponents: Grid, 12-Column, Container

#### Negative Space (네거티브 스페이스)  `negative-space`
- maturity: mainstream
- evidence: standard
- description: Deliberately emptied space that emphasizes the remaining shapes and message. Unlike the view that empty areas must be filled with something, it uses the emptiness itself as a design element to make the subject stand out. It is used for minimal brands and single-message emphasis.
- aliases: White Space, 여백
- bestFor: Minimal brands, single-message emphasis
- build: Generous margin, padding, max-width
- goodWith: Focal Point, Centered Hero
- avoidWith: Density (Compact/Airy)
- reflow: Stack
- avoidFor: Dense dashboards that must hold a lot of information on one screen
- relatedComponents: Container, Hero + Scroll, Single Column

#### Vertical Rhythm (수직 리듬)  `vertical-rhythm`
- maturity: foundational
- evidence: standard
- description: A rhythm that creates flow with a consistent vertical spacing unit
- bestFor: Long body text, documentation layout pages
- lineLength: 45-75ch
- build: CSS, line-height
- goodWith: Baseline Grid, Modular Scale
- reflow: Stack
- avoidFor: Short one-off labels where uneven spacing does no harm
- relatedComponents: Paragraph, Heading, Single Column

#### Density (Compact/Airy) (밀도)  `density-compact-airy`
- maturity: mainstream
- evidence: standard
- description: The choice of making the information density on one screen compact or airy. Unlike fixing spacing to one value, it tightens spacing and row height by context to hold more information, or widens them to give breathing room. Use compact for dashboards and airy for marketing screens.
- bestFor: Compact for dashboards, airy for marketing
- build: spacing tokens, line-height, padding token switching
- goodWith: Dashboard/Analytics Grid, Sectioned Stack
- reflow: Reflow-Heavy
- avoidFor: Cases that force data-table density onto a whitespace-driven brand screen
- relatedComponents: DataTable, List, BentoGrid

#### Padding Scale (패딩 스케일)  `padding-scale`
- maturity: mainstream
- evidence: standard
- description: A system that unifies spacing between components by using only spacing tokens graded as 4, 8, 16. Unlike using arbitrary values such as 13px or 19px as needed, it picks only from a fixed scale so the spacing rhythm is consistent across all screens. It is used for design systems and unifying component spacing.
- bestFor: Design systems, unified component spacing
- build: spacing tokens, CSS custom properties, padding
- goodWith: Modular Scale
- reflow: Stack
- avoidFor: One-off drafts that use arbitrary spacing values as needed
- relatedComponents: Space, Card, Container
