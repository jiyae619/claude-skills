<!-- source: vibedesignlab.net/dictionary/layout-taxonomy v0.4, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Layout Taxonomy, Part 3: Page Archetypes & Space Strategy

Practical archetypes that handle together the page's main task and the relation of the whole screen area

## App & Dashboard

The structural archetype of an application shell centered on work and data manipulation.

#### Holy Grail Layout (홀리그레일)  `holy-grail`
- contentSignals: text=mixed; media=none; repeat=single; hierarchy=two-tier
- sizing: hybrid
- maturity: mainstream
- evidence: standard
- description: The classic five-part split of header, footer, left and right sides and a central body (defined by web.dev and Wikipedia)
- aliases: Three-column Layout, Holy Grail, 3칼럼 레이아웃
- bestFor: General-purpose app shells, admin tools
- avoidFor: Single-message landing pages
- reflow: Reorder
- structure: header/footer + 3 cols
- build: CSS Grid
- relatedComponents: Sidebar, TopAppBar, NavigationRail
- goodWith: Sidebar Nav Shell

#### Sidebar Nav Shell (사이드바 셸)  `sidebar-nav-shell`
- contentSignals: text=mixed; media=none; repeat=single; hierarchy=two-tier
- sizing: hybrid
- maturity: mainstream
- evidence: standard
- description: The standard app shell of left nav + right content
- aliases: App Shell, Nav Drawer Shell
- bestFor: SaaS dashboards, admin
- avoidFor: Read-only content sites
- reflow: Reorder
- structure: sidebar + content
- build: CSS Grid, Position Sticky
- relatedComponents: NavigationDrawer, NavigationRail, Sidebar, Menu
- goodWith: Dashboard/Analytics Grid, Off-canvas Panel

#### Dashboard / Analytics Grid (대시보드 그리드)  `dashboard-grid`
- contentSignals: text=micro; media=accent; repeat=many; hierarchy=flat
- sizing: fluid
- maturity: mainstream
- evidence: standard
- description: A data screen that places KPI, chart and table widgets on a modular grid so several metrics can be scanned at once on one screen. Unlike a simple stack of widgets vertically, it varies the number of grid cells per widget to express importance through area.
- aliases: Widget Grid, 대시보드
- bestFor: Analytics dashboards, monitoring
- avoidFor: Single linear narratives
- reflow: Reflow-Heavy
- build: CSS Grid, grid-auto-flow:dense, Subgrid
- relatedComponents: DataTable, Statistic, Card
- goodWith: Modular Grid, Bento Grid, Density (Compact/Airy)

#### Split-view (Master-Detail) (마스터-디테일)  `split-view-master-detail`
- contentSignals: text=short; media=none; repeat=many; hierarchy=two-tier
- sizing: hybrid
- maturity: mainstream
- evidence: standard
- description: A structure that links a list (master) and detail (detail) side by side (Material canonical: list-detail)
- aliases: List-Detail, List-Detail Pane, 목록-상세
- bestFor: Mail, file managers, settings
- avoidFor: Simple single pages
- reflow: Reflow-Heavy
- structure: list + detail
- build: CSS Grid
- relatedComponents: List, DataTable
- goodWith: Inbox Layout, Supporting Pane

#### Supporting Pane (서포팅 페인)  `supporting-pane`
- contentSignals: text=mixed; media=none; repeat=single; hierarchy=two-tier
- sizing: hybrid
- maturity: mainstream
- evidence: standard
- description: A Material canonical layout that places a supporting panel beside the main area (web apps only)
- aliases: Supporting Panel, 보조 패널
- bestFor: Document editor side panels, property inspectors, tool panels
- avoidFor: Simple single-message pages, narrow mobile-first
- reflow: Reflow-Heavy
- structure: main + supporting (≈70/30)
- build: CSS Grid
- relatedComponents: Drawer, Sheet, Descriptions
- goodWith: Split-view (Master-Detail), Sidebar Nav Shell

#### Kanban / Board (칸반 보드)  `kanban-board`
- contentSignals: text=micro; media=none; repeat=many; hierarchy=flat
- sizing: hybrid
- maturity: mainstream
- evidence: practice
- description: A board that stacks cards vertically in status columns and moves progress state by dragging between columns. Unlike a list that holds everything in one list, the key point is that the column position itself signifies the work stage.
- aliases: Board View, 칸반
- bestFor: Task management, pipelines, collaboration tools
- avoidFor: Linear reading content
- reflow: Reflow-Heavy
- build: Flexbox (horizontal columns), overflow-x:auto, drag-and-drop
- relatedComponents: Card, HorizontalScroll
- goodWith: Horizontal Scroll

#### Inbox Layout (인박스형)  `inbox-layout`
- contentSignals: text=short; media=none; repeat=many; hierarchy=flat
- sizing: hybrid
- maturity: mainstream
- evidence: practice
- description: A message-style structure that arranges folders, message list and preview flowing from left to right so selecting and reading finish on one screen. Unlike splitting the list and detail across screen transitions, it keeps all three areas always visible.
- aliases: Mail Layout, 메일 레이아웃
- bestFor: Mailboxes, notifications, messaging apps
- avoidFor: Marketing and content sites
- reflow: Reflow-Heavy
- build: CSS Grid, grid-template-columns:0.8fr 1.4fr 2fr
- relatedComponents: List, DataTable, Badge
- goodWith: Split-view (Master-Detail)

#### Infinite Canvas (인피니트 캔버스)  `infinite-canvas`
- contentSignals: text=micro; media=dominant; repeat=many; hierarchy=flat
- sizing: fluid
- maturity: experimental
- evidence: practice
- description: A spatial structure explored by drag and zoom on a plane that spreads endlessly with no screen boundary. Unlike linear scrolling that flows from top to bottom, it lets users navigate by free 2D movement, and is used for work surfaces that place objects non-linearly and examine their relationships.
- aliases: Endless Canvas, 무한 캔버스
- bestFor: Whiteboards, spatial editing tools, interactive maps
- avoidFor: Screens that need clear linear navigation and standard document flow
- reflow: Reflow-Heavy
- build: transform:translate, pointer events, Scroll API
- goodWith: Multi-directional Scroll, Editor Workspace
- relatedComponents: HorizontalScroll, ScrollArea

#### Editor Workspace (편집 작업면)  `editor-workspace`
- contentSignals: text=micro; media=dominant; repeat=many; hierarchy=deep
- sizing: hybrid
- maturity: mainstream
- evidence: practice
- description: A purpose-built page that keeps navigation, toolbars, property panels and state in the same work context while the user continuously manipulates a central object or canvas. Unlike a dashboard for reading results, the central work product is the main object and the surrounding areas support editing actions.
- aliases: Editing Workspace, Canvas Editor, 편집기 작업면
- bestFor: Image, document and spatial editors, tools for continuous object manipulation
- avoidFor: Read-only content, single forms, metric-lookup dashboards
- reflow: Reflow-Heavy
- structure: tools + canvas + inspector
- build: CSS Grid, grid-template-columns:minmax(3rem, auto) minmax(0, 1fr) minmax(16rem, 22rem), min-width:0, overflow:hidden
- relatedComponents: Resizable, Splitter, Sidebar, TopAppBar
- goodWith: Supporting Pane, Hybrid Layout, Panel Segmentation
