<!-- source: vibedesignlab.net/dictionary/layout-taxonomy v0.4, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Layout Taxonomy, Part 1: Foundational Principles

The grammar of layout that applies regardless of tool or screen

## Proportion & Balance

Proportion rules that set size and weight between elements. They tune stability and tension.

#### Rule of Thirds (삼분할)  `rule-of-thirds`
- maturity: foundational
- evidence: standard
- description: A composition rule that places key elements at the 4 intersections of lines dividing the screen into thirds horizontally and vertically. Unlike always placing it dead center, it offsets the focal point slightly to create tension and whitespace together. It is used for hero visuals and image-centered layouts.
- bestFor: Hero visuals, image-centered layouts
- build: CSS Grid, repeat(3, 1fr)
- goodWith: Focal Point, Full-bleed Hero
- reflow: Stack
- avoidFor: Screens where an alignment grid takes priority, such as data-dense tables and dashboards
- relatedComponents: FullBleed, Image, Hero + Scroll

#### Golden Ratio (황금비)  `golden-ratio`
- maturity: foundational
- evidence: standard
- description: A classical division rule that splits areas at about 1:1.618. Unlike splitting left and right in half (50:50), it widens one side by 1.618 times to create a stable hierarchy. It is used for body/sidebar width ratios and harmonious divisions.
- aliases: Golden Section, 1.618
- bestFor: Body/sidebar width ratio, harmonious division
- build: grid-template-columns: 1.618fr 1fr, Flexbox
- goodWith: Sidebar + Content
- reflow: Stack
- avoidFor: Side-by-side comparison screens where an equal split is more natural
- relatedComponents: Sidebar, Container, Asymmetric Split

#### Modular Scale (모듈러 스케일)  `modular-scale`
- maturity: mainstream
- evidence: standard
- description: A size system that grows one step at a time by a fixed ratio (e.g. 1.25x). Unlike picking heading sizes arbitrarily by eye, such as 28, 22, 17, it derives each step by multiplying one ratio, so the hierarchy is mathematically consistent. It is used to design type and spacing scales.
- bestFor: Type and spacing scales, consistent hierarchy
- promptExample: Heading size steps built on a 1.25x modular scale
- build: clamp(), calc(), CSS custom properties
- goodWith: Scale Contrast, Vertical Rhythm
- reflow: Stack
- avoidFor: Data tables and code blocks where all text is the same size
- relatedComponents: Heading, Fluid Typography (clamp), Typography

#### Symmetric Balance (대칭 균형)  `symmetric-balance`
- maturity: foundational
- evidence: standard
- description: A layout where left and right (or top and bottom) mirror each other equally around a central axis. Unlike distributing weight asymmetrically, it balances both sides with equal weight to give a static, stable impression. It is used for landing pages that need trust and for centered forms.
- bestFor: Landing pages that need trust, centered forms
- build: Flexbox, justify-content: center, margin: auto
- goodWith: Centered Hero, Centered Form
- avoidWith: Asymmetric Layout
- reflow: Stack
- avoidFor: Asymmetric editorial work that needs dynamic guidance of the eye
- relatedComponents: SplitScreen, Form, Container

#### Asymmetric Balance (비대칭 균형)  `asymmetric-balance`
- maturity: mainstream
- evidence: standard
- description: A layout that balances elements of different size and weight visually through whitespace and position. Unlike symmetry, which matches left and right exactly, it places a small element and whitespace opposite a large element to keep balance while creating a dynamic eye flow. It is used when a modern impression and eye guidance are needed.
- bestFor: Dynamic, modern impression, eye guidance
- build: CSS Grid, grid-template-areas, Flexbox
- goodWith: Split Hero (Text/Visual), Hierarchical Grid
- reflow: Stack
- avoidFor: Centered forms that must give trust through left-right equality
- relatedComponents: Asymmetric Split, BentoGrid, OffsetLayout

#### Optical Balance (시각적 균형)  `optical-balance`
- maturity: foundational
- evidence: standard
- description: An alignment that finely adjusts position and spacing to the perceived center rather than the numerical center. Placing something exactly at the center value makes round shapes and play icons look pulled to one side, so they are shifted slightly to suit the eye. It is used for logo and icon alignment and optical correction inside buttons.
- bestFor: Logo and icon alignment, optical correction inside buttons
- build: transform: translate, Asymmetric padding, Fine margin adjustment
- goodWith: Symmetric Balance
- reflow: Stack
- avoidFor: Uniform grid layouts where numerical alignment alone is enough
- relatedComponents: IconButton, Button, Avatar

#### Van de Graaf Canon (반더그라프 캐논)  `van-de-graaf-canon`
- maturity: foundational
- evidence: standard
- description: A classic book page canon that divides the page diagonally to derive inner and outer margin proportions. Unlike setting margins to the same value on all sides, it widens the outer and bottom margins to reproduce the traditional proportions of a book spread. It is used for print-oriented layouts and book-format pages.
- bestFor: Print-oriented layouts, book-format pages
- build: grid-template-columns, Asymmetric padding, max-width
- goodWith: Manuscript Grid, Macro/Micro Whitespace
- reflow: Stack
- avoidFor: Information-dense web dashboards that minimize margins
- relatedComponents: Container, Paragraph, Single Column

#### Aspect-ratio Discipline (비율 규율)  `aspect-ratio-discipline`
- maturity: mainstream
- evidence: standard
- description: A rule that fixes the aspect ratio of media and cards to one value to protect row alignment and loading stability. Leaving the original image ratio makes row heights uneven and shifts the layout, but fixing the ratio keeps the grid steady. It is used for galleries, thumbnail grids and CLS prevention.
- bestFor: Galleries, thumbnail grids, CLS prevention
- promptExample: All card media fixed at 16:9
- build: aspect-ratio, object-fit: cover
- goodWith: Card Grid, Aspect-ratio Grid
- reflow: Reflow-Heavy
- avoidFor: Pinterest-style variable galleries where height must differ per content
- relatedComponents: AspectRatio, Card Grid, MediaCard
