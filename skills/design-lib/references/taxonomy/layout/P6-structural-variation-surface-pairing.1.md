<!-- source: vibedesignlab.net/dictionary/layout-taxonomy v0.4, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Layout Taxonomy, Part 6: Structural variation, surface pairing

Container and grid surface styles that are independent of the spatial patterns that transform the grid

## Grid-breaking

A structure that deliberately departs from the base grid to create dynamism and character.

#### Broken Grid (브로큰 그리드)  `broken-grid`
- maturity: emerging
- evidence: practice
- description: An asymmetric arrangement that keeps the base column grid but shifts the column width, alignment and start line of only some elements, and overlaps them. Unlike an aligned grid where every block sits neatly in its cell, intentional misalignment creates visual rhythm and character; the key point is that the grid does not vanish entirely but is broken only partially.
- aliases: Asymmetric Grid, Off-grid Layout, 비대칭 그리드
- bestFor: Portfolios, campaigns, strongly individual brands
- avoidFor: Sites where quick scanning and functional consistency are key
- reflow: Reflow-Heavy
- build: CSS Grid, z-index
- goodWith: Overlap/Off-grid, Asymmetric Layout
- avoidWith: Dashboard/Analytics Grid, Comparison Table
- relatedComponents: BrokenGrid, OffsetLayout

#### Deconstructed Grid (해체 그리드)  `deconstructed-grid`
- maturity: experimental
- evidence: practice
- description: A structure that breaks the base grid into pieces and rearranges position, size and alignment to blur the traces of the original lattice. It goes further than the Broken Grid, which only partially shifts cells, by dismantling the grid system itself, so it is used in Editorial and art contexts that aim for avant-garde tension rather than orderly consistency.
- aliases: Deconstruction, 해체주의
- bestFor: Avant-garde Editorial, fashion and art
- avoidFor: Function- and conversion-centric sites
- reflow: Reflow-Heavy
- build: CSS Grid, grid-column, transform
- goodWith: Collage Layout
- relatedComponents: BrokenGrid, CollageLayout

#### Collage Layout (콜라주)  `collage-layout`
- maturity: emerging
- evidence: practice
- description: A structure that overlaps image and text fragments at free positions as if cut and pasted, and scatters them with slight rotation. Unlike a Card Grid that places items to fit cells, it uses absolute positioning and overlap to create the impression of a hand-pasted collage, and is used in narrative portfolios or mood-driven brands to break the monotony of a formal grid.
- aliases: Collage, Cut-and-paste, 콜라주
- bestFor: Narrative portfolios, mood-driven brands
- avoidFor: Readability and quick navigation focus
- reflow: Reflow-Heavy
- build: position:absolute, transform:rotate, z-index
- relatedComponents: OverlappingStack, CollageLayout
- goodWith: Overlap/Off-grid

#### Overlap / Off-grid (오버랩)  `overlap-offgrid`
- maturity: emerging
- evidence: practice
- description: A layout stacked with negative margins and z-axis order so that adjacent elements overlap across cell boundaries. Unlike an ordinary grid that confines blocks within cells and separates them with gaps, the layers overlap to create depth, and it is used in heroes and galleries to move away from flat alignment toward a three-dimensional impression.
- aliases: Overlapping Layout, Off-grid, 겹침 레이아웃
- bestFor: Depth, layered impression
- avoidFor: Data where alignment and consistency matter
- reflow: Reflow-Heavy
- build: position:absolute, negative margin, z-index
- relatedComponents: OverlappingStack, OffsetLayout
- goodWith: Z-axis Layering, Broken Grid

#### Asymmetric Layout (비대칭 레이아웃)  `asymmetric-layout`
- maturity: mainstream
- evidence: practice
- description: A dynamic layout that deliberately distributes the left-right or top-bottom center of weight toward one side. Instead of the stability of a 50/50 symmetric split, it uses asymmetric ratios to guide eye flow and tension, and is used to escape a static grid and give character and direction.
- aliases: Asymmetrical Layout, 비대칭 배치
- bestFor: Tension, eye guidance, escaping the static grid
- avoidFor: Conservative brands where balance and trust matter
- reflow: Stack
- build: CSS Grid
- goodWith: Asymmetric Balance, Hierarchical Grid
- relatedComponents: Asymmetric Split, OffsetLayout

#### Diagonal / Skewed Sections (사선 섹션)  `diagonal-skewed`
- maturity: emerging
- evidence: practice
- description: A structure that divides the screen by cutting section boundaries on a diagonal or slant rather than a horizontal line. Unlike an ordinary Sectioned Stack that stacks neatly in horizontal bands, the oblique boundaries create a dynamic rhythm, and it is used to break monotonous horizontal division and add speed to the flow.
- aliases: Diagonal Sections, Skewed Layout, 사선 분할
- bestFor: Escaping monotonous horizontal division, dynamic rhythm
- avoidFor: Document- and data-centric screens
- reflow: Stack
- build: CSS, clip-path, transform
- relatedComponents: DiagonalGrid, SectionWipe
- goodWith: Sectioned Stack
- avoidWith: Documentation Layout
