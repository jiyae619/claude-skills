<!-- source: vibedesignlab.net/dictionary/layout-taxonomy v0.4, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Layout Taxonomy, Part 2: Gaze and Reading Flow

The paths and priorities along which the user's eyes scan the screen

## Reading Paths

Typical paths along which the gaze moves across the screen. They are the basis for the order of content placement. (Based on NN/g eye-tracking)

#### F-Pattern (F패턴)  `f-pattern`
- maturity: foundational
- evidence: standard
- description: Unlike the assumption that users read the body from top to bottom step by step, this is an NN/g eye-tracking (232 participants) observation that on text-heavy pages the gaze sweeps horizontally across the first two or three lines, then follows only the left edge vertically down, drawing an F. Key information must be put on the left and in the first lines, and the appearance of the F is itself a sign of weak hierarchy design.
- aliases: F-shaped Reading, F자 패턴
- bestFor: Text-heavy lists, search results, blogs
- avoidFor: Pages with a clearly designed visual hierarchy (an F appearing is rather a bad sign)
- build: CSS Grid
- relatedComponents: List, Paragraph, Heading
- goodWith: Single-column Feed, Article/Long-read
- reflow: Stack

#### Z-Pattern (Z패턴)  `z-pattern`
- maturity: mainstream
- evidence: practice
- description: A commonly used model in which, on screens with little text, the gaze moves diagonally from top-left to top-right, then from bottom-left to bottom-right (not directly defined by NN/g). It places the logo and key action along the path through those four corners, gathering the gaze of a minimal landing page onto a single CTA.
- aliases: Z-shaped
- bestFor: Minimal landing pages with little text, single CTA
- avoidFor: Text-dense pages
- build: CSS Grid
- relatedComponents: Button, Oversized Display
- goodWith: Hero-Centric Landing, CTA Banner
- reflow: Stack

#### Layer-Cake Pattern (레이어케이크)  `layer-cake`
- maturity: mainstream
- evidence: standard
- description: Unlike the assumption that every line of text is read, this is an NN/g (2004) scanning observation that users pick out only headings and subheadings like layers of a cake and skip the body between them. It requires a layout whose subheadings are self-sufficient, so that reading one subheading line conveys the gist.
- bestFor: Scannable content with clear subheadings
- avoidFor: Walls of text with weak or no subheadings
- build: CSS Grid
- relatedComponents: Heading, Anchor
- goodWith: Sectioned Stack, Alternating (Zig-zag) Rows
- reflow: Stack

#### Gutenberg Diagram (구텐베르크 다이어그램)  `gutenberg-diagram`
- maturity: foundational
- evidence: practice
- description: A four-quadrant model in which, on pages with uniform information density, the gaze flows from a top-left primary area to a bottom-right terminal area. It holds only when there is no strong visual hierarchy, so it does not apply to screens where size or contrast creates a focal point. It is used as the basis for setting the start and end positions of uniform newspaper-style layouts.
- bestFor: Uniform content pages, newspaper-style layouts
- avoidFor: Pages with a strong visual hierarchy
- build: CSS Grid
- goodWith: Magazine Layout
- reflow: Stack
- relatedComponents: Paragraph, Heading

#### Spotted Pattern (스팟형)  `spotted-pattern`
- maturity: mainstream
- evidence: standard
- description: Unlike the assumption of reading from start to finish, this is non-linear scanning in which users visually pick out only the links, numbers or specific words they seek and skip large chunks of text whole (NN/g). It makes targeted information such as prices or result values stand out through contrast so that search tasks finish quickly.
- bestFor: Search results, price tables, comparison screens, search tasks
- avoidFor: Narratives that must be read sequentially
- build: CSS Grid
- relatedComponents: DataTable, Tag
- goodWith: Comparison Table, Pricing Page
- reflow: Reflow-Heavy

#### Commitment / Zigzag (지그재그)  `commitment-zigzag`
- maturity: mainstream
- evidence: standard
- description: Unlike the assumption of skimming and scanning, this is a high-engagement, immersive path in which users follow an alternating left-right layout and read nearly every word in turn (NN/g). It requires a layout that alternates image and text in a zigzag to create a storytelling rhythm.
- aliases: Commitment Pattern
- bestFor: Storytelling landing pages, high-engagement content
- avoidFor: Data where quick scanning is key
- build: CSS Grid
- goodWith: Alternating (Zig-zag) Rows, Layer-Cake Pattern
- reflow: Reorder
- relatedComponents: Image, Heading, Paragraph
