<!-- source: vibedesignlab.net/dictionary/layout-taxonomy v0.4, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Layout Taxonomy, Part 1: Foundational Principles

The grammar of layout that applies regardless of tool or screen

## Grid Systems

The structural skeleton for placing content. It is the baseline for every layout decision.

#### Manuscript Grid (원고 그리드)  `manuscript-grid`
- sizing: fixed
- maturity: foundational
- evidence: standard
- description: A type area that runs the body text in a single column with margins on both sides. If h1 and p define the meaning of the text, this is the layout decision that defines the width and position the text occupies. Limiting the width to 45-75 characters creates readability.
- bestFor: Long-form body text, e-books, read-only screens
- structure: 1 column
- lineLength: 45-75ch
- build: CSS, max-width:65ch, margin:auto
- avoidFor: Work screens that compare many metrics at once or need to use the full screen width
- relatedComponents: Container, Paragraph, Heading
- goodWith: Vertical Rhythm, Baseline Grid
- avoidWith: Dashboard/Analytics Grid

#### Column Grid (컬럼 그리드)  `column-grid`
- maturity: foundational
- evidence: standard
- description: The basic skeleton that divides the screen width into vertical columns of equal width and aligns content to those lines. Unlike splitting loosely with flex, it uses fixed columns and gutters as the reference so that the start and end of every element line up. It is used for the body sections of most web pages.
- aliases: Multi-column Grid, 다단 그리드
- bestFor: Body sections of most web pages
- structure: 2-6 columns
- promptExample: Body on a 6-column grid, 24px gutter
- build: CSS Grid, grid-template-columns, gap
- relatedComponents: Grid, Container, Box
- goodWith: Modular Grid, Margin & Gutter
- avoidFor: Screens where free placement and irregular canvas movement are central

#### Modular Grid (모듈러 그리드)  `modular-grid`
- maturity: foundational
- evidence: standard
- description: A lattice where columns and rows intersect to form uniform modules (cells), fixing vertical alignment lines as well as horizontal ones. Wrapping cards with flex alone leaves row heights uneven, but this binds rows and columns together and confines tiles to the lattice. It is used for card galleries and product lists.
- bestFor: Card galleries, product lists, uniform tile layouts
- structure: cols × rows cells
- build: CSS Grid, grid-template-columns, grid-auto-rows, gap
- relatedComponents: Grid, Card, Container
- goodWith: Card Grid, Bento Grid, Aspect-ratio Grid
- avoidFor: Galleries where card heights and flow vary widely and empty space must be tolerated

#### Hierarchical Grid (위계 그리드)  `hierarchical-grid`
- maturity: foundational
- evidence: standard
- description: A grid that breaks the uniform lattice and irregularly varies cell sizes and positions according to content importance. Unlike the Modular Grid, which keeps every cell the same size, it assigns larger areas to key items to create hierarchy. It is used for magazines and for editorial work that needs asymmetric emphasis.
- bestFor: Magazines, editorial work that needs asymmetric emphasis
- build: CSS Grid, grid-template-areas, Subgrid
- relatedComponents: Grid, Box, Card
- goodWith: Magazine Layout, Asymmetric Balance
- avoidFor: Table-style screens where every item must be compared at the same density and width

#### Baseline Grid (베이스라인 그리드)  `baseline-grid`
- maturity: foundational
- evidence: standard
- description: A system that aligns the baseline of every line to a common horizontal grid to unify vertical rhythm. The default line spacing of p and h1 varies, but this ties line-height and spacing to multiples of one unit (e.g. 8px) so lines align horizontally. It is strict in print and approximated on the web with Vertical Rhythm.
- bestFor: Line alignment in multi-column text, print-grade typography
- lineLength: 45-75ch
- build: CSS, line-height (multiples of 8px)
- relatedComponents: Paragraph, Heading
- goodWith: Vertical Rhythm, Manuscript Grid
- avoidFor: Screens where a common baseline creates no meaning, such as short card copy or free-height content

#### Compound Grid (복합 그리드)  `compound-grid`
- maturity: emerging
- evidence: standard
- description: A compound structure that overlays two or more grids with different column counts on the same surface. Unlike a single grid that uses only 12 columns, it alternates 2-column and 3-column rhythms within one page to create variation. It is used for advanced editorial work that needs rhythm changes.
- bestFor: Advanced editorial work with rhythm changes
- build: CSS Grid, grid-template-columns, Subgrid
- relatedComponents: Grid, Container, Box
- goodWith: Magazine Layout
- avoidWith: Centered Form
- avoidFor: Screens that need one uniform width and a simple reading flow

#### 12-Column System (12컬럼 시스템)  `twelve-column`
- maturity: mainstream
- evidence: standard
- description: The standard web grid that divides the screen into 12 and freely combines divisors such as 4, 6 and 8 for widths. Unlike deciding the column count case by case, it uses the common denominator 12 to redistribute widths by the same rule at every breakpoint. It is used as the default grid for responsive web in general.
- aliases: 12-col Grid, Bootstrap Grid, 반응형 그리드
- bestFor: Responsive web in general, default grid for design systems
- structure: 12 cols (Material: 4/8/12)
- promptExample: Based on 12 columns, cards take 4 columns at md
- build: CSS Grid, repeat(12, 1fr), grid-column: span
- relatedComponents: Grid, Container, Box
- goodWith: Card Grid, Holy Grail Layout
- avoidFor: Fixed single canvases or work surfaces based on free coordinates

#### Swiss / International Grid (스위스 그리드)  `swiss-grid`
- maturity: foundational
- evidence: standard
- description: A classic typographic grid that adds flush-left alignment and asymmetric placement to strict grid alignment. Unlike filling safely with center alignment, it sticks every element sharply to the grid lines and builds tension through deliberate asymmetry. It is used for information-dense archives and minimal brands.
- aliases: International Typographic Style, 스위스 스타일
- bestFor: Information-dense archives, minimal brands
- build: CSS Grid, grid-template-areas, align-items: start
- relatedComponents: Grid, Container, Box
- goodWith: Modular Grid, Asymmetric Balance
- avoidFor: Screens that need a simple, immediate interaction hierarchy rather than decorative asymmetry
