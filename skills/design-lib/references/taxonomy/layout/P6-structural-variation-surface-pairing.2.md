<!-- source: vibedesignlab.net/dictionary/layout-taxonomy v0.4, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Layout Taxonomy, Part 6: Structural variation, surface pairing

Container and grid surface styles that are independent of the spatial patterns that transform the grid

## Region Composition & Boundary Logic

A style-neutral structural principle that determines the roles of regions, their overlap, media weight and Semantic Boundaries.

#### Semantic Boundaries (의미 경계)  `semantic-boundaries`
- maturity: foundational
- evidence: standard
- description: A structural rule that divides regions only at points where meaning, role or state changes. It does not slice every block into equal units and keeps only the divisions needed to read comparison criteria and group relationships. Whether the actual divisions appear as lines, surfaces or Negative Space is decided separately by the pairing style.
- aliases: Meaningful Regions, Semantic Sections, 의미 구획
- bestFor: Comparison Tables, record lists, screens that read price and status side by side
- avoidFor: Compositions that split every block to the same level or chop a single narrative into small pieces
- reflow: Reflow-Heavy
- build: semantic sections, CSS Grid, grid-template-areas, row-gap, column-gap
- relatedComponents: Box, Table, Descriptions, DataTable
- goodWith: Comparison Table, Dashboard / Analytics Grid, Density (Compact/Airy)

#### Panel Segmentation (패널 분할)  `panel-segmentation`
- maturity: mainstream
- evidence: standard
- description: A structural pattern that assigns an independent spatial region to each persistent role, such as navigation, work surface and properties. It keeps the central work wide while making visible at all times which region the surrounding tools and status belong to; the border and background treatment of panels is decided by a separate pairing style.
- aliases: Pane Segmentation, Role-based Panels, 역할 패널
- bestFor: Editors, admin tools, data work screens, composite app shells
- avoidFor: Pages centered on linear reading or a single action
- reflow: Reorder
- build: CSS Grid, grid-template-columns:minmax(12rem, auto) minmax(0, 1fr) minmax(16rem, 22rem), min-width:0, overflow:hidden
- relatedComponents: Resizable, Splitter, Sidebar, Drawer
- goodWith: Holy Grail Layout, Supporting Pane, Hybrid Layout

#### Overlay Regions (오버레이 영역)  `overlay-regions`
- maturity: mainstream
- evidence: standard
- description: A structural pattern that keeps the main work surface and places auxiliary regions such as tools, legends and inspectors in a separate z-axis space above it. It specifies stacking order and input pass-through rules to make clear which region is in front and what it operates.
- aliases: Floating Regions, Overlay Panels, 부유 패널
- bestFor: Controls over maps, media, canvas tools, immersive visuals
- avoidFor: Reading-centric screens where body text or comparison data must not be covered
- reflow: Reflow-Heavy
- build: position:absolute, inset, z-index, isolation:isolate, pointer-events
- relatedComponents: Popover, Drawer, Sheet, OverlappingStack
- goodWith: Z-axis Layering, Supporting Pane, Full-bleed Hero

#### Media-dominant Regions (미디어 중심 영역)  `media-dominant-regions`
- maturity: mainstream
- evidence: practice
- description: A structural pattern that assigns most of a region to an image or video and compresses the title, description and actions into a small auxiliary region. Unlike a split that divides text and media equally, media dominates the spatial ratio, and the background blending method is decided by a separate pairing style.
- aliases: Media-led Regions, Visual-dominant Sections, 미디어 중심 구획
- bestFor: Portfolios, campaigns, work introductions, brand screens where visual narrative comes first
- avoidFor: Information-dense screens that must show precise comparison, long explanations and many controls at once
- reflow: Stack
- build: CSS Grid, grid-template-rows:minmax(0, 6fr) auto, aspect-ratio, object-fit:cover, min-height:0
- relatedComponents: Image, AspectRatio, FullBleed
- goodWith: Full-Bleed Content, Aspect-ratio Discipline, Visual Anchor
