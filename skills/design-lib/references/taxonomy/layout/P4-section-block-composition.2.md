<!-- source: vibedesignlab.net/dictionary/layout-taxonomy v0.4, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Layout Taxonomy, Part 4: Section & Block Composition

Layout patterns for one section within a page (structure axis)

## Modular Arrangement

Structural patterns that arrange several content units in a grid or in groups.

#### Bento Grid (벤토 그리드)  `bento-grid`
- contentSignals: text=micro; media=accent; repeat=few; hierarchy=two-tier
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: Compartmentalizes content with boxes of different sizes, like a compartment lunchbox. Bigger box = higher hierarchy (rising since 2024, no standard definition)
- aliases: Bento Box Layout, Modular Grid, 벤토 박스
- bestFor: Feature summaries, product introductions, dashboard widgets
- avoidFor: Linear progression, in-depth content
- reflow: Reflow-Heavy
- promptExample: Six features in a Bento Grid, only the first cell 2x larger
- build: CSS Grid, Subgrid
- relatedComponents: BentoCard, Card, Statistic
- goodWith: Modular Grid, Dashboard/Analytics Grid

#### Uniform Card Grid (균일 카드 그리드)  `uniform-card-grid`
- contentSignals: text=short; media=balanced; repeat=many; hierarchy=flat
- sizing: fluid
- maturity: mainstream
- evidence: standard
- description: A standard grid that repeats cards of identical size at the same spacing. Unlike Bento, which varies sizes, every cell is uniform, lining up equal items with no hierarchy, and it is used to show collections with a variable item count, such as lists, catalogs and galleries.
- aliases: Uniform Card Grid, 카드 그리드
- bestFor: Lists, catalogs, galleries
- avoidFor: Single linear narratives
- reflow: Reflow-Heavy
- build: CSS Grid
- relatedComponents: BaseCard, MediaCard, ElevatedCard
- goodWith: Aspect-ratio Discipline, Mosaic / Tile

#### Masonry (메이슨리)  `masonry`
- contentSignals: text=micro; media=dominant; repeat=many; hierarchy=flat
- sizing: fluid
- maturity: emerging
- evidence: standard
- description: A layout that flows items of varying heights by column to fill with no gaps. Unlike a card grid that aligns rows, each item drops into the shortest column and removes vertical gaps, and it is used for image galleries with different ratios and pinboards. It is unsuitable for comparisons where item order or alignment matters.
- aliases: Grid-lanes, Pinterest Layout, 메이슨리
- bestFor: Image-focused galleries, pinboards
- avoidFor: Comparisons where item order and alignment matter
- reflow: Reflow-Heavy
- build: CSS Grid, column-count, JS
- relatedComponents: MediaCard, Gallery
- goodWith: Native CSS Masonry, Masonry Gallery

#### Mosaic (모자이크)  `mosaic`
- contentSignals: text=micro; media=dominant; repeat=many; hierarchy=two-tier
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: A grid that fills a surface by fitting together tiles of different sizes. Unlike the Uniform Card Grid, it mixes large and small tiles to give visual strong and weak emphasis while still filling the whole surface with no gaps, and is used for surfaces that need visual interest, such as media displays and category grids.
- aliases: Tile Mosaic, 모자이크
- bestFor: Media displays, category grids
- avoidFor: Uniform comparison lists
- reflow: Reflow-Heavy
- build: CSS Grid
- relatedComponents: MediaCard, Image
- goodWith: Bento Grid

#### Stacked Cards (스택 카드)  `stacked-cards`
- contentSignals: text=short; media=accent; repeat=few; hierarchy=flat
- maturity: emerging
- evidence: practice
- description: A layout that stacks cards overlapping along the z-axis instead of spreading them on a plane, expressing depth and order. Unlike a grid that allows simultaneous comparison, it focuses attention on the single top card at a time, and is used for flows that are paged through in sequence, such as step emphasis and swipe decks.
- aliases: Card Stack, Swipe Deck, 카드 덱
- bestFor: Step emphasis, swipe decks
- avoidFor: Lists that need simultaneous comparison
- reflow: Stack
- build: position:absolute, z-index, transform, JS
- relatedComponents: StackedCard, SwipeableCard
- goodWith: Sticky Stacking Cards, Z-axis Layering

#### Tile Cluster (타일 클러스터)  `tile-cluster`
- contentSignals: text=micro; media=accent; repeat=few; hierarchy=flat
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: A layout that bundles related tiles with spacing and groups to partition them into clusters. Unlike a grid that spreads all cells at equal spacing, it widens the whitespace between bundles to visualize membership, and is used for surfaces where group boundaries carry meaning, such as category hubs and feature bundles.
- aliases: Grouped Tiles, 타일 묶음
- bestFor: Category hubs, feature bundles
- avoidFor: Single-flow content
- reflow: Reflow-Heavy
- build: CSS Grid
- relatedComponents: Card, Chip
- goodWith: Spatial Grouping
