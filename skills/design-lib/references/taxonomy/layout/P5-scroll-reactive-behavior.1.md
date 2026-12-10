<!-- source: vibedesignlab.net/dictionary/layout-taxonomy v0.4, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Layout Taxonomy, Part 5: Scroll & Reactive Behavior

Dynamic layout behavior that changes with scroll and viewport

## Scroll-driven

A behavior pattern in which content unfolds or appears according to scroll position.

#### Single-Page Scroll (원페이지 스크롤)  `single-page-scroll`
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: A structure that gathers content that would be split across several pages into one document, navigated only by scrolling and anchor jumps. Unlike a multi-page site that separates screens by routing, the key point is that it reads as a single flow with no page transitions.
- aliases: One-page, Onepager, 원페이지
- bestFor: Small brands, events, portfolios
- avoidFor: Services with a lot of information that need routing-based separation
- reflow: Stack
- build: CSS Grid, scroll-behavior:smooth, Scroll Snap
- goodWith: Scroll Snap Sections, Sectioned Stack
- relatedComponents: ScrollSnap, NavigationMenu, Button

#### Scrollytelling (스크롤리텔링)  `scrollytelling`
- maturity: mainstream
- evidence: practice
- description: A behavior in which text and visuals engage and unfold step by step as scrolling progresses. Unlike a static article that shows everything at once, it keeps the screen fixed and converts scroll position into progress to change scenes. Implement it with the Scroll API.
- aliases: Scroll-driven Storytelling, Scrollytelling, 스크롤 스토리텔링
- bestFor: Data stories, long-form narratives, annual reports
- avoidFor: Screens built for quick information access and functionality
- reflow: Stack
- build: Scroll API, position:sticky, IntersectionObserver
- relatedComponents: ScrollScrubbing, PinnedContentSwap, ScrollReveal
- goodWith: Narrative Scroll, Pinned Section

#### Scroll-triggered Reveal (스크롤 리빌)  `scroll-triggered-reveal`
- maturity: mainstream
- evidence: practice
- description: A behavior in which elements appear gradually the moment they enter the viewport. Unlike a static page that exposes everything from the start, it detects the moment of entry and creates pacing with fades or slides. Use IntersectionObserver to detect entry.
- aliases: Scroll Reveal, Scroll-triggered Animation, 스크롤 등장
- bestFor: Progressive disclosure, pacing
- avoidFor: Data that must be fully visible immediately
- reflow: Stack
- build: IntersectionObserver, Scroll API, CSS Transition
- relatedComponents: ScrollReveal, StaggeredReveal, FadeTransition
- goodWith: Progressive Disclosure Layout, Sectioned Stack

#### Parallax (패럴럭스)  `parallax`
- maturity: mainstream
- evidence: practice
- description: An effect that creates depth by giving each layer a different scroll speed. Unlike flat scrolling where all layers move at the same speed, the background moves slowly and the foreground quickly to produce a three-dimensional feel. It carries performance and accessibility costs, so limit it to immersive heroes.
- aliases: Parallax Scroll, 시차 스크롤
- bestFor: Immersive heroes, story sections
- avoidFor: Performance- and accessibility-sensitive screens, dashboards
- reflow: Stack
- build: Scroll API, transform: translate3d, will-change
- relatedComponents: Parallax, AmbientBackground
- goodWith: Full-bleed Hero, Z-axis Layering
- avoidWith: Dashboard/Analytics Grid

#### Horizontal Scroll (가로 스크롤)  `horizontal-scroll`
- maturity: emerging
- evidence: practice
- description: A behavior that has users navigate content along the horizontal axis rather than the vertical. Unlike default vertical scrolling, it lays items out horizontally so galleries or timelines are swept sideways. Implement it with overflow-x: auto.
- aliases: Horizontal Scrolling, 가로 스크롤
- bestFor: Galleries, timelines, work listings
- avoidFor: Body text reading, standard navigation expectations
- reflow: Reflow-Heavy
- build: overflow-x: auto, Scroll API, scroll-snap-type
- relatedComponents: HorizontalScroll, Carousel
- goodWith: Kanban / Board, Pinned Section

#### Scroll Snap Sections (스크롤 스냅)  `scroll-snap-sections`
- maturity: mainstream
- evidence: standard
- description: A behavior in which scrolling stops and aligns precisely at each section boundary. Unlike ordinary scrolling that stops anywhere, it fixes stop points per section to create a slide-style full-page experience. Specify the snap axis with scroll-snap-type.
- aliases: Full-page Scroll, Scroll Snapping, 스크롤 스냅
- bestFor: Slide-style full-page experience
- avoidFor: Long body text that needs free scrolling
- reflow: Stack
- build: scroll-snap-type, scroll-snap-align
- relatedComponents: ScrollSnap
- goodWith: Single-Page Scroll

#### Multi-directional Scroll (멀티 디렉셔널 스크롤)  `multi-directional-scroll`
- maturity: experimental
- evidence: practice
- description: A grid-style two-axis scroll that navigates horizontally and vertically at the same time. Unlike linear scrolling that flows in only one direction, it lets users move freely up, down, left and right across a plane, and is used for maps and archive browsing. It is unsuitable for services that need linear navigation.
- aliases: 2D Scroll, 다방향 스크롤
- bestFor: Interactive maps, archive browsing
- avoidFor: Services that need clear linear navigation
- reflow: Reflow-Heavy
- build: Scroll API, overflow: auto, transform
- goodWith: Infinite Scroll / Infinite Canvas
- relatedComponents: ScrollArea, Carousel

#### Narrative Scroll (내러티브 스크롤)  `narrative-scroll`
- maturity: emerging
- evidence: practice
- description: A behavior that uses scroll progress as a timeline to drive scene transitions and motion in a set order. Unlike simple reveal effects, it ties the entrance and exit of multiple elements to scroll progress. Implement it with the Scroll API in layered long-form storytelling.
- aliases: Choreographed Scroll, 내러티브 스크롤
- bestFor: Layered long-form storytelling
- avoidFor: Function- and data-centric screens
- reflow: Stack
- build: Scroll API, position:sticky, scroll-timeline
- relatedComponents: ScrollScrubbing, PinnedContentSwap
- goodWith: Scrollytelling, Pinned Section
