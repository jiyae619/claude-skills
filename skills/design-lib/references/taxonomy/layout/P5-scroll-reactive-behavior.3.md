<!-- source: vibedesignlab.net/dictionary/layout-taxonomy v0.4, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Layout Taxonomy, Part 5: Scroll & Reactive Behavior

Dynamic layout behavior that changes with scroll and viewport

## Implementation Enablers (CSS)

CSS mechanisms that make layouts possible. They are tools that implement the patterns above, not "patterns" chosen by intent. Keep them distinct from patterns.

#### CSS Subgrid (enabler) (CSS 서브그리드)  `css-subgrid`
- maturity: emerging
- evidence: standard
- description: A CSS mechanism that connects a child grid so it aligns directly to the parent's track lines. It is not a pattern chosen by intent but a tool that enables nested grid alignment. Apply it with the subgrid value when matching the internal row heights of cards.
- aliases: subgrid
- bestFor: Consistent alignment inside cards, Compound Grid implementation
- avoidFor: When a legacy browser fallback is mandatory
- build: subgrid, grid-template-rows
- goodWith: Card Grid, Magazine Layout
- reflow: Reflow-Heavy
- relatedComponents: Grid, Card

#### Container Queries (enabler) (컨테이너 쿼리)  `container-queries`
- maturity: emerging
- evidence: standard
- description: A CSS mechanism that changes styles in response to the width of its own container rather than the viewport. Unlike media queries that are based on the whole screen, it uses the parent's width as the reference and enables reusable responsiveness. Designate the target with container-type.
- aliases: @container, 컨테이너 쿼리
- bestFor: True responsive implementation of reusable components
- avoidFor: Simple page-level responsiveness (media queries are enough)
- build: container-type, @container
- goodWith: Fluid (clamp) Layout, Card Grid
- reflow: Reflow-Heavy
- relatedComponents: Card, Container

#### Native CSS Masonry (enabler) (네이티브 메이슨리)  `native-css-masonry`
- maturity: experimental
- evidence: standard
- description: A CSS specification for building a brick-style layout of varying heights without a JS library. Unlike JS Masonry, which computed coordinates and positioned items absolutely, it lets the grid flow to fill empty space. Standardization and implementation are still in progress, so a fallback is needed.
- aliases: grid masonry, grid-lanes
- bestFor: Native implementation of the Masonry pattern
- avoidFor: Production that needs browser support (fallback required)
- build: grid-template-rows: masonry, CSS Grid
- goodWith: Masonry, Masonry Gallery
- reflow: Reflow-Heavy
- relatedComponents: Masonry, Gallery

#### :has() Conditional (enabler) (:has() 조건부)  `has-conditional`
- maturity: emerging
- evidence: standard
- description: A CSS mechanism that changes the parent's layout depending on the presence or state of a child. Unlike existing selectors that could not reach up to the parent, it enables conditional layout without JS. Check child conditions with :has() to switch grid or card composition.
- aliases: :has(), parent selector
- bestFor: Conditional grid and card implementation without JS
- avoidFor: Legacy browser fallback required
- build: :has(), CSS Grid
- goodWith: Container Queries (enabler)
- reflow: Reflow-Heavy
- relatedComponents: Grid, Card

#### Aspect-ratio Grid (비율 그리드)  `aspect-ratio-grid`
- sizing: fluid
- maturity: mainstream
- evidence: standard
- description: A grid that makes uniform tiles by fixing the width-to-height ratio of each cell. Unlike layouts where cells become uneven depending on content height, a fixed ratio gives consistent media tiles. Specify the cell ratio with aspect-ratio to prevent CLS.
- aliases: Ratio Grid, 비율 격자
- bestFor: Consistent media tiles, CLS prevention
- avoidFor: When height must vary with the content
- reflow: Reflow-Heavy
- build: aspect-ratio, CSS Grid
- relatedComponents: AspectRatio, MediaCard
- goodWith: Card Grid, Aspect-ratio Discipline

#### Style Queries (enabler) (스타일 쿼리)  `style-queries`
- maturity: experimental
- evidence: standard
- description: A next-generation CSS mechanism that changes internal layout using a container's style values as the condition. Unlike Container Queries, which only look at width, it adapts to style state such as custom properties. Query it with @container style(); support is limited.
- aliases: @container style()
- bestFor: Theme- and state-based adaptive component implementation
- avoidFor: Current production (support is very limited)
- build: @container style(), custom properties
- goodWith: Container Queries (enabler)
- reflow: Reflow-Heavy
- relatedComponents: Card, Container
