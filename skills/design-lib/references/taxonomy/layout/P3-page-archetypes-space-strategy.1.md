<!-- source: vibedesignlab.net/dictionary/layout-taxonomy v0.4, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Layout Taxonomy, Part 3: Page Archetypes & Space Strategy

Practical archetypes that handle together the page's main task and the relation of the whole screen area

## Landing & Marketing

The overall structural archetype of a marketing page that leads visitors to conversion. (No standard exists; a field of industry practice)

#### Hero-Centric Landing (히어로 중심 랜딩)  `hero-centric-landing`
- contentSignals: text=short; media=balanced; repeat=few; hierarchy=two-tier
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: A standard landing page composed of a strong hero plus lower sections (not directly defined by NN/g)
- aliases: Hero + Scroll, Above-the-fold Landing, 히어로 배너
- bestFor: First introduction of a product or service, driving conversion
- avoidFor: App shells/dashboards whose purpose is immediate access to data and features
- reflow: Stack
- build: CSS Grid
- relatedComponents: Button, Oversized Display, Heading
- goodWith: Centered Hero, Sectioned Stack, Z-Pattern

#### Long-form Sales Page (롱폼 세일즈)  `long-form-sales`
- contentSignals: text=long; media=accent; repeat=many; hierarchy=deep
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: A sales page that stacks a persuasion logic at length as the user scrolls, in the order of problem statement, evidence, proposal and objection handling. Unlike a general landing page that only lists information, the section order itself is a narrative device that drives the purchase decision.
- aliases: Sales Letter, 세일즈 레터
- bestFor: High-involvement products, selling lectures and courses
- avoidFor: Quick decisions, simple information delivery
- reflow: Stack
- build: CSS Grid, Scroll Snap, Position Sticky (CTA)
- relatedComponents: Statistic, Card, Button
- goodWith: Layer-Cake Pattern, Testimonial Wall

#### Sectioned Stack (섹션 스택)  `sectioned-stack`
- contentSignals: text=mixed; media=balanced; repeat=many; hierarchy=two-tier
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: The most common landing structure, which stacks independent sections vertically
- aliases: Stacked Sections, 섹션 적층
- bestFor: Most marketing pages
- avoidFor: Data screens that need simultaneous comparison and exploration
- reflow: Stack
- promptExample: Section stack in the order hero / features / testimonials / pricing / CTA
- build: CSS Grid
- relatedComponents: Card, Button, Statistic
- goodWith: Feature Grid, CTA Banner, Layer-Cake Pattern

#### Pricing Page (가격 페이지)  `pricing-page`
- contentSignals: text=micro; media=none; repeat=few; hierarchy=flat
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: A conversion-critical page that stands pricing plan columns side by side so users compare item by item horizontally. Unlike a list that merely enumerates prices, its essence is aligning the same item in the same row so differences read at once.
- aliases: Pricing Table, 요금제 비교
- bestFor: SaaS pricing plans, subscription products
- avoidFor: Single price, free services
- reflow: Stack
- build: CSS Grid, Subgrid (item alignment)
- relatedComponents: DataTable, ActionCard, Button
- goodWith: Comparison Table, Spotted Pattern

#### Coming-soon / Teaser (티저)  `coming-soon-teaser`
- contentSignals: text=micro; media=accent; repeat=single; hierarchy=flat
- sizing: fixed
- maturity: mainstream
- evidence: practice
- description: A minimal page that leaves only a key one-liner and a signup form in the center of the screen before launch. It is not a main landing page with sections removed, but a structure deliberately emptied to keep only a single conversion (pre-registration).
- aliases: Launch Page, Waitlist, 사전예약
- bestFor: Pre-registration, waitlist collection
- avoidFor: Exploring the main service
- reflow: Stack
- build: Flexbox, min-height:100vh, place-items:center
- relatedComponents: Form, Input, Button
- goodWith: Centered Hero, Centered Form

## Content & Editorial

The structural archetype of content-heavy pages centered on the reading experience.

#### Magazine Layout (매거진 레이아웃)  `magazine-layout`
- contentSignals: text=long; media=balanced; repeat=few; hierarchy=deep
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: A magazine-style structure that mixes multi-column layouts and full-width images
- aliases: Editorial Grid, 에디토리얼 그리드
- bestFor: Editorial media, feature articles
- avoidFor: Simple forms, app shells
- reflow: Reflow-Heavy
- lineLength: 45-75ch
- build: CSS Grid, Subgrid
- relatedComponents: Heading, Image, Blockquote
- goodWith: Hierarchical Grid, Compound Grid

#### Article / Long-read (아티클·롱리드)  `article-longread`
- contentSignals: text=long; media=accent; repeat=single; hierarchy=two-tier
- sizing: fixed
- maturity: mainstream
- evidence: standard
- description: A reading-centered structure that inserts media into single-column body text
- aliases: Single Column, One-column Article, 단일 컬럼
- bestFor: Blog posts, news articles, essays
- avoidFor: Large-scale data comparison and exploration
- reflow: Stack
- structure: 1 column
- lineLength: 45-75ch (66ch recommended)
- build: max-width:65ch, margin:auto
- relatedComponents: Paragraph, Heading, Blockquote, Image
- goodWith: F-Pattern, Vertical Rhythm

#### Two-column Editorial (2단 에디토리얼)  `two-column-editorial`
- contentSignals: text=long; media=none; repeat=single; hierarchy=two-tier
- sizing: fixed
- maturity: mainstream
- evidence: standard
- description: A structure that places notes, quotes and references alongside the body column to attach supporting information without breaking the flow. Unlike a single column that inserts them between body text, it keeps the body rhythm through horizontal juxtaposition.
- bestFor: Writing with many notes and quotes, academic content
- avoidFor: Narrow mobile-first screens
- reflow: Stack
- structure: 2 columns
- lineLength: 45-75ch
- build: CSS Grid, grid-template-columns:2fr 1fr
- relatedComponents: Paragraph, Descriptions
- goodWith: Sidebar + Content

#### Sidebar + Content (사이드바+본문)  `sidebar-content`
- contentSignals: text=long; media=accent; repeat=single; hierarchy=two-tier
- sizing: hybrid
- maturity: mainstream
- evidence: standard
- description: A structure split into a fixed sidebar and a variable body (official pattern of web.dev and MDN)
- aliases: Two-pane, 사이드바 레이아웃
- bestFor: Documentation sites, wikis, blog indexes
- avoidFor: Single-message landing pages, minimal portfolios
- reflow: Reorder
- structure: aside + main
- lineLength: 65ch (body)
- build: CSS Grid, Position Sticky
- relatedComponents: Sidebar, NavigationDrawer, List
- goodWith: Documentation Layout, Sticky Header/Sidebar

#### Documentation Layout (문서형)  `documentation-layout`
- contentSignals: text=long; media=accent; repeat=single; hierarchy=deep
- sizing: hybrid
- maturity: mainstream
- evidence: standard
- description: A 3-column documentation structure of left nav + body + right table of contents
- aliases: Docs Layout, Three-pane Docs
- bestFor: Developer documentation, handbooks, guides
- avoidFor: Marketing & Landing
- reflow: Reorder
- structure: nav + main + toc
- lineLength: 65-75ch
- build: CSS Grid, Position Sticky
- relatedComponents: Sidebar, Anchor, Tree, Breadcrumb
- goodWith: Sidebar + Content, Sticky Header/Sidebar

#### Full-Bleed Content (풀블리드 콘텐츠)  `full-bleed-content`
- contentSignals: text=long; media=dominant; repeat=single; hierarchy=two-tier
- sizing: hybrid
- maturity: mainstream
- evidence: practice
- description: A technique that limits the body width while letting only specific elements (images, quotes, background sections) bleed to the left and right screen edges (a term borrowed from print)
- aliases: Full-Bleed, Edge-to-edge, Full-width Breakout, 풀블리드
- bestFor: Emphasizing images and background sections in 1-column articles/blogs, immersive visuals
- avoidFor: Data-dense UI where every element must follow a width-limited grid
- reflow: Reflow-Heavy
- structure: constrained body + breakout
- lineLength: 65ch (body) + exception elements
- build: CSS Grid
- relatedComponents: Image, Blockquote
- goodWith: Article / Long-read, Magazine Layout
