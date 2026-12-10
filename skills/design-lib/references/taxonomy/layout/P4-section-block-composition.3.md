<!-- source: vibedesignlab.net/dictionary/layout-taxonomy v0.4, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Layout Taxonomy, Part 4: Section & Block Composition

Layout patterns for one section within a page (structure axis)

## Feature & CTA Blocks

Section block patterns that emphasize information for persuasion and conversion.

#### Feature Grid (피처 그리드)  `feature-grid`
- contentSignals: text=short; media=accent; repeat=few; hierarchy=flat
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: A feature introduction block that bundles an icon, title and short description into one cell and lists them in a grid. Unlike prose explanation, it parallels items at equal size so benefits can be scanned at a glance, and is used for the feature summary section of a landing page. It does not suit in-depth explanation or comparison between items.
- aliases: Feature Cards, 기능 그리드
- bestFor: Feature and benefit summary sections
- avoidFor: In-depth explanation, comparison
- reflow: Reflow-Heavy
- build: CSS Grid
- relatedComponents: Card, BentoCard, Statistic
- goodWith: Sectioned Stack, Card Grid

#### Comparison Table (비교 표)  `comparison-table`
- contentSignals: text=micro; media=none; repeat=few; hierarchy=flat
- sizing: fluid
- maturity: mainstream
- evidence: standard
- description: A table structure that sets items as rows and comparison targets as columns and fills a value in each cell. Unlike narrative description, it contrasts differences side by side on the same baseline, and is used to help people choose pricing plans or product specs. Columns collapse on narrow screens, so a card-style rearrangement is needed.
- aliases: Feature Comparison, Pricing Table, 비교 표
- bestFor: Pricing plan and product spec comparison
- avoidFor: Narrative explanation
- reflow: Reflow-Heavy
- build: CSS Grid
- relatedComponents: DataTable, Table, Descriptions
- goodWith: Pricing Page, Spotted Pattern

#### Testimonial Wall (후기 월)  `testimonial-wall`
- contentSignals: text=short; media=accent; repeat=many; hierarchy=flat
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: A block that packs testimonial cards densely like a wall to show the volume of social proof. Unlike a layout that spaces out one or two testimonials, it gathers many on one surface so the scale of trust itself leaves an impression, and is used in the persuasion stretch just before conversion. The cards usually have different heights, so it is filled with Masonry.
- aliases: Testimonial Grid, Social Proof Wall, 후기 벽
- bestFor: Building trust, persuasion just before conversion
- avoidFor: Feature comparison, data
- reflow: Reflow-Heavy
- build: CSS Grid
- relatedComponents: Card, Avatar, Rate
- goodWith: Masonry Gallery, Long-form Sales Page

#### Stat / Metric Band (지표 밴드)  `stat-band`
- contentSignals: text=micro; media=none; repeat=few; hierarchy=flat
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: A block that emphasizes a few key numbers at equal intervals in one horizontal band. Unlike burying figures in body text, it pulls out only the metrics and lines them up in large type to imprint achievements instantly, and is used to expose trust indicators. It does not suit data that needs contextual explanation.
- aliases: Metrics Strip, KPI Band, 지표 띠
- bestFor: Emphasizing achievements, exposing trust indicators
- avoidFor: Data that needs contextual explanation
- reflow: Stack
- build: Flexbox
- relatedComponents: Statistic, Separator / Divider
- goodWith: Scan Stoppers

#### CTA Banner (CTA 배너)  `cta-banner`
- contentSignals: text=micro; media=none; repeat=single; hierarchy=two-tier
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: A block that puts a message and a button in a one-line emphasis band to prompt action. Unlike burying a link in body text, it makes the band stand out with background color or contrast to stop the gaze, and is used at conversion points between sections or at the end of a page. It does not suit informational body text.
- aliases: Call-to-action Band, CTA Strip, CTA 띠
- bestFor: Prompting conversion between sections and at the page end
- avoidFor: Informational body text
- reflow: Stack
- build: Flexbox
- relatedComponents: Button, Alert, Oversized Display
- goodWith: Scan Stoppers, Sectioned Stack

#### Logo Cloud (로고 클라우드)  `logo-cloud`
- contentSignals: text=none; media=accent; repeat=many; hierarchy=flat
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: A trust block that lists customer or partner logos in a row or grid to borrow authority. Unlike a text reference list, it lays out familiar logos visually to transfer trust in a brief moment, and is used below the hero or in conversion stretches. It is not the place for explaining product features.
- aliases: Logo Bar, Client Logos, 로고 바
- bestFor: Emphasizing references, lending authority
- avoidFor: Explaining product features
- reflow: Reflow-Heavy
- build: Flexbox
- relatedComponents: Image, Marquee
- goodWith: Stat / Metric Band
