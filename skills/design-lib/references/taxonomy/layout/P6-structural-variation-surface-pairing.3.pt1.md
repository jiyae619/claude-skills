<!-- source: vibedesignlab.net/dictionary/layout-taxonomy v0.4, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Layout Taxonomy, Part 6: Structural variation, surface pairing (part 1 of 2)

Container and grid surface styles that are independent of the spatial patterns that transform the grid


## Container & Grid Pairing Styles (continued)

#### Seamless Surface Continuity (무경계 연속면)  `seamless-surface-continuity`
- maturity: mainstream
- evidence: practice
- description: A pairing style in which adjacent containers share the same surface and remove all outlines, dividers, shadows and scrims, so the transition shows through Negative Space alone. Unlike a card that merely lacks a border, the tone and depth of the surface continue too, so it reads as one canvas.
- aliases: Seamless Containers, Borderless Surface, 연속 표면
- bestFor: Long-form reading, campaign narratives, calm content flow
- avoidFor: Dense work screens that must instantly distinguish role and state boundaries
- build: background:inherit, border:0, box-shadow:none, row-gap, padding-block
- relatedComponents: Box, Container, FramelessCard
- goodWith: Article / Long-read, Sectioned Stack, Full-Bleed Content
- avoidWith: Comparison Table, Dashboard / Analytics Grid

#### Single-axis Rule Separation (단일축 괘선 구획)  `single-axis-rule-separation`
- maturity: foundational
- evidence: standard
- description: A pairing style that does not wrap containers in closed boxes and repeats only a thin rule in one direction, along the logical block axis or inline axis. Unlike an exposed grid that reveals a line network on both axes, it marks only a one-directional reading rhythm.
- aliases: Rule-separated Containers, Directional Dividers, 단일 방향 구분선
- bestFor: Editorial sections, long lists, settings groups, column-based information
- avoidFor: Screens where each container has its own independent operation scope and needs a closed boundary
- build: border-block-start:1px solid, border-inline-start:1px solid, inline-size:100%, row-gap, column-gap
- relatedComponents: Separator / Divider, Box, Container
- goodWith: Magazine Layout, Sectioned Stack, Vertical Rhythm
- avoidWith: Masonry Gallery, Collage Layout

#### Parallel Rule Hierarchy (병렬 괘선 위계)  `parallel-rule-hierarchy`
- maturity: emerging
- evidence: practice
- description: A pairing style that places single and double rules together along one axis and uses the gap and thickness between lines as editorial Hierarchy. Where a single-axis rule only marks repeating flow, this style distinguishes section endings, article-group clusters, and headers and bottom closures with different rule combinations.
- aliases: Double-rule Editorial System, Parallel Rules, 겹선 편집 체계
- bestFor: Newspapers, magazines, catalogs, record-style indexes, and screens where section boundaries matter
- avoidFor: Soft continuous surfaces, app status displays, high-density dashboards where lines become visual noise
- build: border-block-start, border-block-end, border-block-width, border-block-style:double, gap, rule token
- relatedComponents: Separator / Divider, Box, Container
- goodWith: Single-axis Rule Separation, Exposed Grid Framing, Textured Substrate
- avoidWith: Seamless Surface Continuity, Translucent Backdrop Surfaces

#### Outlined Containers (윤곽 컨테이너)  `outlined-containers`
- maturity: mainstream
- evidence: standard
- description: A pairing style that draws each container's closed perimeter with a border and leaves a gutter between containers. Unlike ruled divisions that mark only some boundaries or an exposed grid where multiple cells share a line network, each surface reads as an independent box.
- aliases: Bordered Containers, Outlined Panels, 윤곽 패널
- bestFor: Options, pricing cards, independent states, screens that clearly separate operation scopes
- avoidFor: Screens that must let a single long narrative be read without interruption
- build: border:1px solid, border-color, gap, background:transparent
- relatedComponents: OutlinedCard, Box, Grid
- goodWith: Card Grid, Comparison Table, Uniform Card Grid
- avoidWith: Full-Bleed Content, Article / Long-read

#### Exposed Grid Framing (노출 그리드 프레임)  `exposed-grid-framing`
- maturity: emerging
- evidence: practice
- description: A pairing style that exposes, in the visual language of the screen, the track line network shared by two or more rows and columns. Unlike the closed outline of an individual box, internal lines run through multiple cells and visually reveal the alignment system of the grid itself.
- aliases: Visible Grid Network, Structural Grid Lines, 그리드 구조선
- bestFor: Editorial, exhibition, campaign, brand screens that lead with a structural impression
- avoidFor: Content where soft immersion and a long reading flow take priority
- build: CSS Grid, gap:0, shared borders, Subgrid
- relatedComponents: Separator / Divider, Grid, Box
- goodWith: Modular Grid, Swiss / International Grid, Sectioned Stack
- avoidWith: Article / Long-read, Centered Form

#### Partial Boundary Rhythm (부분 경계 리듬)  `partial-boundary`
- maturity: emerging
- evidence: practice
- description: A pairing style that does not enclose the whole container and connects only partial boundaries on the key axis to mark the start and flow of a region.
- aliases: Partial Rules, 부분 괘선
- bestFor: Editorial lists, indexes, quiet section transitions
- avoidFor: Dense UI that must instantly distinguish independent operation areas
- build: border-block-start, border-inline-end, mask-image, gap
- relatedComponents: Separator / Divider, Box
- goodWith: Sectioned Stack, Magazine Layout
- avoidWith: Comparison Table

### Surface Separation

#### Tonal Surface Separation (톤 차이 표면 분리)  `tonal-surface-separation`
- maturity: mainstream
- evidence: standard
- description: A pairing style that uses the background tone difference between adjacent surfaces, rather than borders or shadows, as the main dividing signal. Unlike a continuous surface sharing the same color, it marks containment with graded surface tokens such as base, layer 1 and layer 2.
- aliases: Filled Surfaces, Layer Tones, 톤 레이어
- bestFor: App shells, dashboards, sidebars, nested forms and settings screens
- avoidFor: Screens where background tone differences repeat excessively as decoration rather than information meaning
- build: background-color, surface tokens, layer tokens, color-scheme
- relatedComponents: FilledCard, Box, Container
- goodWith: Dashboard / Analytics Grid, Sidebar Nav Shell, Supporting Pane
- avoidWith: Full-Bleed Content

#### Shadow-elevated Surfaces (그림자 부유면)  `shadow-elevated-surfaces`
- maturity: mainstream
- evidence: standard
- description: A pairing style that uses an outer box-shadow and occlusion as the main signal so the container appears lifted above the background. To distinguish it from a simple tone difference, the shadow must be an actual separation signal, and the same shadow is not repeated on every block.
- aliases: Elevated Containers, Floating Surfaces, 부유 컨테이너
- bestFor: Temporary tools, selected cards, auxiliary containers that must float above the background
- avoidFor: Screens such as tables and documents where flat alignment is key, or where shadows accumulate excessively
- build: box-shadow, position:relative, z-index, isolation:isolate
- relatedComponents: ElevatedCard, Box, Sheet
- goodWith: Card Grid, Overlay Regions, Stacked Cards
- avoidWith: Comparison Table, Documentation Layout

#### Textured Substrate (질감 바탕면)  `textured-substrate`
- maturity: emerging
- evidence: practice
- description: A pairing style that lays a low-contrast repeating texture, independent of information structure, under a page or large region to give the plane a material feel.
- aliases: Paper Grain, Material Substrate, 질감 기층
- bestFor: Editorial, brand campaigns, archive screens
- avoidFor: Screens where small type and high information density take priority
- build: background-image, noise texture, background-size, contrast-safe fallback
- relatedComponents: Box, Container
- goodWith: Single-axis Rule Separation, Seamless Surface Continuity
- avoidWith: Dashboard / Analytics Grid

### Background Integration

