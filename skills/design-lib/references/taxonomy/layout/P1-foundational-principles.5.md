<!-- source: vibedesignlab.net/dictionary/layout-taxonomy v0.4, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Layout Taxonomy, Part 1: Foundational Principles

The grammar of layout that applies regardless of tool or screen

## Space Model & Stability

How a layout occupies space (fluid, fixed, hybrid) and how it avoids breaking. It is the top-level decision made before choosing a structure, and a stability principle that prevents overflow, shift, holes and imbalance.

### Space allocation model

#### Fluid Layout (유동형)  `fluid-layout`
- maturity: foundational
- evidence: standard
- sizing: fluid
- description: A space model where areas occupy the available width proportionally with fr, %, or flex-grow and grow with the viewport. Unlike fixed px boxes, content widens along with the screen, so no idle space is left on large screens. It is used for feeds, dashboards and galleries with variable content amounts.
- bestFor: Variable content amount, dashboards, feeds, galleries, large-screen use
- avoidFor: Body text where line length and image ratio must be strictly controlled (it becomes excessively wide)
- reflow: Stack
- build: fr, %, flex-grow, minmax()
- relatedComponents: Grid, Flex, Container
- goodWith: Card Grid, Dashboard / Analytics Grid, Single-column Feed

#### Fixed Layout (고정형)  `fixed-layout`
- maturity: foundational
- evidence: standard
- sizing: fixed
- description: A space model that centers a fixed px width (or max-width) box and keeps it constant regardless of viewport. Unlike Fluid Layout, the content width does not change, so line length and alignment are controlled precisely, but large screens get idle margins on both sides. It is used for body readability and print-oriented screens.
- bestFor: Body readability (65ch) control, print-oriented, precise alignment
- avoidFor: Dashboards that must fill large screens (risk of idle margins)
- reflow: Stack
- build: max-width, width(px), margin:auto
- relatedComponents: Container
- goodWith: Manuscript Grid, Centered Form, Article / Long-read

#### Hybrid Layout (혼합형)  `hybrid-layout`
- maturity: foundational
- evidence: standard
- sizing: hybrid
- description: A space model that mixes fixed px for some areas (nav, sidebar) with fluid fr for others (body). Unlike all-fixed or all-fluid approaches, it gives each area a rule that fits its role, so the nav stays steady while the body fills the screen. Most real-world work, such as app shells, documents and Split-view (Master-Detail), uses this model.
- bestFor: App shells, documents, Split-view (Master-Detail) (most real-world work)
- avoidFor: Simple single pages where all areas must be equal
- reflow: Reorder
- build: grid-template-columns: 280px 1fr, minmax(), flex-shrink:0
- relatedComponents: Sidebar, NavigationDrawer, Grid
- goodWith: Holy Grail Layout, Sidebar + Content, Split-view (Master-Detail)

### Space-filling rule

#### Space Saturation (공간 포화)  `space-saturation`
- maturity: foundational
- evidence: practice
- description: A principle of filling the screen deliberately so that no unnecessary idle space or awkward holes remain. Unlike stacking content from the top and leaving the bottom empty, it saturates the areas to fit the frame. It is distinguished from intentional Negative Space, where the whitespace itself is the message.
- bestFor: Screens that must be used to the full, such as dashboards and landing pages
- avoidFor: Minimal and premium screens where whitespace itself is the message
- build: flex: 1, grid 1fr, min-height: 100vh
- relatedComponents: Grid, Flex
- goodWith: Bento Grid, Dashboard / Analytics Grid
- avoidWith: Negative Space

#### Region Sizing Policy (영역 정책)  `region-sizing-policy`
- maturity: foundational
- evidence: practice
- description: A principle that decides which areas stay fluid and which are fixed according to planning intent and content policy. Unlike carelessly laying out all areas as fr or fixing all as px, it assigns rules by role, such as fixed nav and fluid body. It is the key decision in Hybrid Layout design.
- bestFor: Screens whose areas have different roles, such as app shells and documents
- avoidFor: Single-area screens (no policy decision needed)
- build: grid-template-columns: 280px 1fr, flex-shrink:0, flex:1
- relatedComponents: Sidebar, Grid
- goodWith: Hybrid Layout, Holy Grail Layout

#### Balanced Fill (균형 충전)  `balanced-fill`
- maturity: foundational
- evidence: practice
- description: A principle of filling areas to match the space model while avoiding imbalance where only one side is wide open. Unlike an awkward layout with leftovers hanging off one large block, it distributes area weight evenly so the layout looks complete. It is an Optical Balance rule paired with saturation (no holes).
- bestFor: Any composition that places several areas on one screen
- avoidFor: Intentional asymmetric emphasis where tension is the goal
- build: flex-basis, grid fr ratio balance
- relatedComponents: Grid, Flex
- goodWith: Space Saturation, Asymmetric Balance

### Stability guardrails

#### Overflow Containment (오버플로 제어)  `overflow-containment`
- maturity: foundational
- evidence: standard
- description: A principle that prevents flex and grid children from overflowing their cells because of content, causing horizontal scroll and breakage. Because the child min-width default is auto, long text, URLs and images push the cell out, so min-width:0 with overflow and text-wrap confines the content inside the cell. It blocks the number one cause of layout instability.
- bestFor: Any flex/grid that holds variable content (long titles, URLs, tables)
- avoidFor: Applies almost always (exceptions are rare)
- build: min-width: 0, overflow: hidden/auto, text-overflow: ellipsis, overflow-wrap
- relatedComponents: Container, Grid, Flex
- goodWith: Hybrid Layout, Sidebar + Content

#### Intrinsic Sizing (내재 크기)  `intrinsic-sizing`
- maturity: foundational
- evidence: standard
- description: A principle of sizing areas safely to the amount the content needs. Unlike fixing with px so content overflows or leaves leftover space, it lets areas adapt to content with min-content, max-content, fit-content and minmax(). It reduces breakage from cells that cannot hold their content.
- bestFor: Cells with variable content length (tags, labels, button rows)
- avoidFor: Alignment grids where width must be fixed deliberately
- build: min-content, max-content, fit-content, minmax()
- relatedComponents: Grid, Container
- goodWith: Fluid Layout, Card Grid

#### CLS Prevention (레이아웃 시프트 방지)  `cls-prevention`
- maturity: foundational
- evidence: standard
- description: A principle that prevents cumulative layout shift (CLS), where images, embeds and fonts load late and push content. Unlike leaving the height empty and filling it later, it reserves space in advance with aspect-ratio, width/height and min-height so nothing shifts when loading finishes. It is directly tied to perceived stability and Core Web Vitals.
- bestFor: Any page with images, embeds or dynamic content
- avoidFor: Applies almost always
- build: aspect-ratio, width/height attributes, min-height, font-display
- relatedComponents: AspectRatio, Image, Skeleton
- goodWith: Aspect-ratio Discipline, Card Grid

#### Stacking Discipline (스태킹 규율)  `stacking-discipline`
- maturity: foundational
- evidence: standard
- description: A principle that prevents z-index conflicts from stacking modals, dropdowns and headers in the wrong order. Unlike improvising values such as 999999, it manages the stacking context with a z-index scale and isolation. It protects the stability of overlay and overlapping layouts.
- bestFor: Screens with overlap, such as modals, dropdowns and overlaps
- avoidFor: Flat, single-layer static pages
- build: z-index scale, isolation: isolate, position
- relatedComponents: Modal / Dialog, OverlappingStack, Popover
- goodWith: Overlap / Off-grid, Figure-Ground, Overlay Regions
