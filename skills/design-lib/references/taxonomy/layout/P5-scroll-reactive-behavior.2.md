<!-- source: vibedesignlab.net/dictionary/layout-taxonomy v0.4, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Layout Taxonomy, Part 5: Scroll & Reactive Behavior

Dynamic layout behavior that changes with scroll and viewport

## Sticky & Stacking

A behavior that pins or stacks elements to preserve scroll context.

#### Sticky Header/Sidebar (스티키 헤더·사이드바)  `sticky-header-sidebar`
- maturity: mainstream
- evidence: standard
- description: A behavior in which the top or side stays attached and fixed while scrolling (position: sticky)
- aliases: Sticky Nav, Affix, 고정 헤더
- bestFor: Persistent navigation, document table of contents
- avoidFor: When it takes up too much space on small screens
- reflow: Reorder
- build: Position Sticky
- relatedComponents: Affix, TopAppBar, Sidebar
- goodWith: Documentation Layout, Sidebar + Content

#### Pinned Section (핀드 섹션)  `pinned-section`
- maturity: mainstream
- evidence: practice
- description: A behavior that pins one section to the screen and swaps only the content inside it step by step. Unlike the usual layout where a section flows away with the scroll, it holds the container in place and transitions only its interior. Pin the section with position:sticky.
- aliases: Pinned Scroll, Sticky Pin, 핀 고정
- bestFor: Multi-step story on a single screen
- avoidFor: Quick navigation, short pages
- reflow: Stack
- build: position:sticky, IntersectionObserver
- relatedComponents: PinnedContentSwap, ScrollScrubbing
- goodWith: Scrollytelling, Horizontal Scroll

#### Sticky Stacking Cards (스티키 스택 카드)  `sticky-stacking-cards`
- maturity: emerging
- evidence: practice
- description: A behavior in which cards pile up and overlap on top of each other as you scroll. Unlike an ordinary list where cards flow separately, each card is stuck at the same top position with sticky to give an accumulating impression. Implement it with position:sticky.
- aliases: Stacking Cards, Sticky Stack, 스택 카드
- bestFor: Step emphasis, product feature lists
- avoidFor: Lists that need simultaneous comparison
- reflow: Stack
- build: position:sticky, z-index
- relatedComponents: StickyStacking, StackedCard
- goodWith: Stacked Cards

#### Sticky Scroll Reveal (스티키 스크롤 리빌)  `sticky-scroll-reveal`
- maturity: emerging
- evidence: practice
- description: A behavior in which one visual stays fixed while the adjacent text is swapped by scrolling. Unlike the usual layout where text and image flow together, it holds the visual element with sticky and changes only the explanation step by step. Implement it with position:sticky.
- aliases: Sticky Side Scroll, 고정 스크롤 전환
- bestFor: Product explanations, feature step introductions
- avoidFor: Short content, simple pages
- reflow: Stack
- build: position:sticky, IntersectionObserver
- relatedComponents: PinnedContentSwap, ScrollReveal
- goodWith: Pinned Section, 50-50 Block

## Responsive Transformation

An adaptive pattern in which the layout is reconfigured according to viewport size. (Luke Wroblewski's 5 patterns, adopted by web.dev)

#### Mobile-first Stack (모바일 우선 스택)  `mobile-first-stack`
- sizing: fluid
- maturity: mainstream
- evidence: standard
- description: A strategy of stacking into a single column on small screens and expanding upward (Luke W: mostly fluid)
- aliases: Mostly Fluid, Mobile-first, 모바일 우선
- bestFor: The default starting point for all responsive web
- avoidFor: Desktop-only high-density tools
- reflow: Stack
- promptExample: Mobile is a 1-column stack, 3 columns from md and up
- build: CSS Grid, Flexbox
- goodWith: Card Grid, Sectioned Stack
- relatedComponents: Flex, Grid, Container

#### Reflow / Reorder (리플로우)  `reflow-reorder`
- maturity: mainstream
- evidence: standard
- description: A rearrangement that changes element order and flow according to screen width (Luke W: column drop / layout shifter)
- aliases: Column Drop, Layout Shifter, 리오더
- bestFor: Content whose priority differs by device
- avoidFor: When DOM order matters for accessibility (caution)
- reflow: Reorder
- build: CSS Grid, order
- goodWith: Mobile-first Stack
- relatedComponents: Grid, Flex

#### Off-canvas Panel (오프캔버스)  `off-canvas-panel`
- maturity: mainstream
- evidence: standard
- description: A panel hidden off-screen and brought out by sliding. Unlike an always-visible sidebar, it pushes the panel outside on narrow screens and opens it only when needed to save space. Handle entry and exit with transform: translateX.
- aliases: Off-canvas, Drawer Nav, 오프캔버스
- bestFor: Mobile navigation, filter panels
- avoidFor: Core navigation that must always be visible
- reflow: Reorder
- build: transform: translateX, transition
- relatedComponents: Drawer, NavigationDrawer, Sheet
- goodWith: Sidebar Nav Shell

#### Priority+ Navigation (프라이오리티+)  `priority-plus-navigation`
- maturity: emerging
- evidence: practice
- description: A navigation that shows only high-priority items to fit the available width and folds the rest into a More menu. Unlike an ordinary menu that wraps or gets cut off when width runs short, it automatically places overflowing items into an overflow menu. Use it for responsive handling of menus with many items.
- aliases: Priority Plus, 우선순위 내비
- bestFor: Responsive handling of menus with many items
- avoidFor: Menus with few items that all remain visible
- reflow: Reorder
- build: Flexbox, ResizeObserver
- relatedComponents: NavigationMenu, DropdownMenu, Menu
- goodWith: Off-canvas Panel

#### Fluid (clamp) Layout (플루이드 레이아웃)  `fluid-clamp-layout`
- sizing: fluid
- maturity: mainstream
- evidence: standard
- description: A layout that scales steplessly with screen width, without breakpoints. Unlike media queries where values jump at each range, typography and spacing flow smoothly in proportion to width changes. Bind the minimum, preferred and maximum values with clamp().
- aliases: Fluid Layout, Tiny Tweaks, 유동 레이아웃
- bestFor: Fluid typography and spacing, smooth responsiveness
- avoidFor: Cases that need entirely different arrangements per range
- reflow: Stack
- build: clamp(), min(), max()
- relatedComponents: Fluid Typography (clamp)
- goodWith: Modular Scale, Container Queries (enabler)
