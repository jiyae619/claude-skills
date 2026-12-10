<!-- source: vibedesignlab.net/dictionary/layout-taxonomy v0.4, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Layout Taxonomy, Part 4: Section & Block Composition

Layout patterns for one section within a page (structure axis)

## Hero Composition

Layout variants of the first-screen hero area. The section that decides first impressions.

#### Centered Hero (중앙 히어로)  `centered-hero`
- contentSignals: text=micro; media=none; repeat=single; hierarchy=two-tier
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: The simplest hero, aligning the headline and CTA vertically on one central axis of the screen. It leaves the left and right margins symmetrically empty to gather the gaze on a single message, and is used for minimal compositions that carry the first impression with copy alone, with no visual split.
- aliases: Centered Hero Section, 중앙 정렬 히어로
- bestFor: Single message, minimal brands
- avoidFor: Multi-comparison content
- reflow: Stack
- build: Flexbox
- relatedComponents: Oversized Display, Button, Heading
- goodWith: Symmetric Balance, Negative Space

#### Split Hero (Text/Visual) (분할 히어로)  `split-hero`
- contentSignals: text=short; media=balanced; repeat=single; hierarchy=two-tier
- sizing: hybrid
- maturity: mainstream
- evidence: practice
- description: A composition that splits the hero into two columns, text on the left and a visual on the right. Unlike the central single-axis hero, it shows copy and the product image at the same time with equal weight, and is used to convey what is being said and what it is together on one screen.
- aliases: Two-column Hero, 50/50 Hero, 분할 히어로
- bestFor: Introductions accompanied by product screenshots or illustrations
- avoidFor: A single powerful message
- reflow: Stack
- structure: 50-50 or 60-40
- promptExample: Hero with text on the left and product image on the right at 6:4
- build: CSS Grid
- relatedComponents: Image, Button, Oversized Display
- goodWith: Asymmetric Balance

#### Full-bleed Hero (풀블리드 히어로)  `full-bleed-hero`
- contentSignals: text=micro; media=dominant; repeat=single; hierarchy=two-tier
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: A hero where an image or video fills right to the viewport edge. Unlike ordinary sections confined within container margins, the visual element occupies the full screen width, and it is used on campaign first screens that put brand mood and immersion ahead of information delivery.
- aliases: Full-screen Hero, 전체폭 히어로
- bestFor: Visually strong brands, campaigns
- avoidFor: Information-dense, function-centered screens
- reflow: Stack
- build: CSS Grid
- relatedComponents: Image, VideoBackground, Oversized Display
- goodWith: Visual Anchor, Overlay Hero

#### Overlay Hero (오버레이 히어로)  `overlay-hero`
- contentSignals: text=micro; media=dominant; repeat=single; hierarchy=two-tier
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: A hero that overlays text on the same layer over background media. Unlike a composition that stacks image and copy above and below, it layers them on one surface to save space, but legibility collapses if the background contrast is low, so darken the background or add a gradient overlay.
- aliases: Text-over-image Hero, 오버레이 히어로
- bestFor: Delivering an immersive visual and message together
- avoidFor: Cases where low contrast puts legibility at risk
- reflow: Stack
- build: position:absolute, z-index
- relatedComponents: Image, Oversized Display, AmbientBackground
- goodWith: Figure-Ground, Full-bleed Hero

#### Video / Animated Hero (영상 히어로)  `video-hero`
- contentSignals: text=micro; media=dominant; repeat=single; hierarchy=two-tier
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: A hero that draws attention with background video or motion. Unlike full-bleed with a still image, it catches the eye through movement itself to emphasize a product demo or mood, but autoplay video burdens performance, data and accessibility, so a still fallback image and muted playback are the default.
- aliases: Video Background Hero, 영상 배경 히어로
- bestFor: Product demos, emphasizing mood
- avoidFor: Performance- and accessibility-sensitive screens
- reflow: Stack
- build: position:absolute, object-fit:cover, z-index
- relatedComponents: VideoBackground, Oversized Display, KineticTypography
- goodWith: Overlay Hero, Visual Anchor

## Split & Juxtaposition

Layouts that divide one section into two or more to create contrast and comparison.

#### Split-screen (스플릿 스크린)  `split-screen`
- contentSignals: text=short; media=balanced; repeat=single; hierarchy=flat
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: A composition that splits the entire viewport into two panels and gives both sides equal visual weight. Unlike an ordinary section where one side dominates, it sets two choices or a dual narrative against each other as equals, and is used for forks such as login versus signup and for authentication screens. Scalability is low when content grows.
- aliases: Split 50/50, Dual-panel, Vertical Split, Two-column hero, 분할 화면
- bestFor: Presenting two choices or a dual narrative at once, authentication pages
- avoidFor: Content-heavy pages (low scalability)
- reflow: Stack
- structure: 50-50
- build: CSS Grid
- relatedComponents: Image, Button
- goodWith: Split-screen Auth, Split Hero (Text/Visual)

#### 50-50 Block (50-50 블록)  `fifty-fifty-block`
- contentSignals: text=short; media=balanced; repeat=single; hierarchy=flat
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: A section block that splits text and media at half widths. Unlike body text where only text flows, it pairs an explanation and the image showing it left and right, and is used to convince with words and pictures at once about a single feature. Chaining several develops into Alternating (Zig-zag) Rows.
- aliases: Media-Text Block, 반반 블록
- bestFor: Feature introductions, text + image pairs
- avoidFor: Single-message emphasis
- reflow: Stack
- structure: 50-50
- build: CSS Grid
- relatedComponents: Image, Heading, Paragraph
- goodWith: Alternating (Zig-zag) Rows

#### Alternating (Zig-zag) Rows (교차 행)  `alternating-rows`
- contentSignals: text=short; media=balanced; repeat=few; hierarchy=flat
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: A layout that stacks half-and-half blocks in several rows, alternating the left-right placement of text and image on each row. Unlike a list that repeats the same alignment, it breaks monotony with a zigzag rhythm, and is used to introduce several features in sequence. It is unsuitable for data where quick scanning is key.
- aliases: Zig-zag Layout, Alternating Two-Column, 좌우 교차
- bestFor: Listing several features with rhythm
- avoidFor: Data where quick scanning is key
- reflow: Reorder
- structure: alternating 50-50 rows
- lineLength: 65ch
- build: CSS Grid
- relatedComponents: Image, Heading, Paragraph
- goodWith: 50-50 Block, Commitment / Zigzag

#### Asymmetric Two-up (비대칭 2분할)  `asymmetric-two-up`
- contentSignals: text=short; media=balanced; repeat=single; hierarchy=two-tier
- sizing: fluid
- maturity: emerging
- evidence: practice
- description: A split into two areas of different widths. Unlike the 50-50 split that divides left and right equally, it varies the weight, such as 60-40 or 70-30, to create a primary-secondary hierarchy, and is used for sections that emphasize one side's content while adding supporting information. It does not suit equal comparison.
- aliases: Asymmetric Split, 60/40, 70/30, 비대칭 분할
- bestFor: Sections with a primary/secondary content hierarchy
- avoidFor: Comparisons where the two elements must be fully equal
- reflow: Stack
- structure: 60-40 / 70-30
- build: CSS Grid
- relatedComponents: Image, Heading
- goodWith: Asymmetric Balance, Hierarchical Grid
