<!-- source: vibedesignlab.net/dictionary/ux-taxonomy v0.3, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# UX Taxonomy, Part 2: Navigation Design

How do users navigate the information structure?

## Navigation Models

The prototype of the service's overall navigation structure. Directly affects routing, layout, and menu composition

#### Sidebar + Nested Pages
- description: Sidebar + nested pages
- promptExample: Notion type: tree sidebar + nested pages
- scope: Routing, recursive DB

#### Sidebar + Flat Content
- description: Sidebar + flat content
- promptExample: Linear type: sidebar menu → flat list
- scope: Layout, routing

#### Top Nav + Contextual Sidebar
- description: Top nav + contextual sidebar
- promptExample: GitHub type: top tabs → per-section sidebar
- scope: Dual navigation

#### Bottom Tab Bar
- description: Bottom tab bar
- promptExample: 5 tabs fixed at the bottom on mobile
- scope: Mobile routing

#### Navigation Rail
- description: Navigation rail
- promptExample: Left icon rail on tablet/desktop
- scope: Responsive transition

#### Top Tab Bar
- description: Top tab bar
- promptExample: Tab switching at the top of the content area
- scope: In-section switching

#### Drawer Navigation
- description: Drawer navigation
- promptExample: Hamburger → slide drawer
- scope: Mobile menu

#### Hub-and-spoke
- description: Hub and spoke
- promptExample: Settings type: list → detail, always returns to the list
- scope: List↔detail routing

#### Sequential / Wizard
- description: Sequential / wizard
- promptExample: 5-step form: 1→2→...→submit
- scope: Step routing, state management

#### Dashboard-centric
- description: Dashboard-centric
- promptExample: The dashboard is home, with entry into each module
- scope: Dashboard widgets

#### Canvas / Freeform
- description: Canvas / freeform
- promptExample: Objects placed on an infinite canvas
- scope: Canvas engine, zoom/pan

#### Conversational
- description: Conversational
- promptExample: Navigation based on chat threads
- scope: Chat UI, thread DB

#### Feed-based
- description: Feed-based
- promptExample: An infinite-scroll feed is the main surface
- scope: Feed API, infinite scroll

#### Command Palette
- description: Command palette
- promptExample: Search every action/page with ⌘K
- scope: Power-user routing

#### Split View
- description: Split View
- promptExample: Left list + right detail shown at the same time
- scope: Split-view (Master-Detail)

#### Breadcrumb + Drilldown
- description: Breadcrumbs + drill-down
- promptExample: Progressive entry into categories + return via breadcrumbs
- scope: Deep hierarchy navigation

#### Fullscreen Immersive
- description: Full-screen immersive
- promptExample: Minimal navigation, full-screen content
- scope: Canvas, media viewer

#### Timeline / Feed Nav
- description: Timeline / feed navigation
- promptExample: An infinite-scroll feed is the axis of exploration
- scope: Feed API

## Navigation Types

Navigation elements with a specific role within a page

#### Global Navigation (GNB)
- description: Global navigation
- promptExample: GNB: logo + 5 main menus + utility
- scope: Header layout

#### Local Navigation (LNB)
- description: Local navigation
- promptExample: Settings LNB: profile/security/notifications/billing
- scope: Side menu within a section

#### Contextual Navigation
- description: Contextual navigation
- promptExample: Products viewed together, related categories
- scope: Recommendation UI, data relationships

#### Utility Navigation
- description: Utility navigation
- promptExample: Language, login, search, notifications
- scope: Header right-side composition

#### Courtesy Navigation
- description: Service navigation
- promptExample: Terms, privacy, customer center
- scope: Footer composition

#### Footer Navigation
- description: Footer navigation
- promptExample: Main categories + service links
- scope: Footer layout

#### Guided Navigation
- description: Guide navigation
- promptExample: 3-step guided tour
- scope: Onboarding UI

#### Sitemap Page
- description: Sitemap page
- promptExample: The whole structure at a glance
- scope: Auxiliary page

#### A-Z Index Page
- description: A-Z index page
- promptExample: Glossary A-Z index
- scope: Index page

#### Contextual Action Bar
- description: Contextual action bar
- promptExample: Bulk action bar at the top when items are selected
- scope: Bulk action UI
