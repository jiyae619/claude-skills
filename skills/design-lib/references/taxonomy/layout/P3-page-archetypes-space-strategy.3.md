<!-- source: vibedesignlab.net/dictionary/layout-taxonomy v0.4, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Layout Taxonomy, Part 3: Page Archetypes & Space Strategy

Practical archetypes that handle together the page's main task and the relation of the whole screen area

## Feed & Gallery

The archetype of browsing structures that list content units in a flow or grid.

#### Single-column Feed (단일 컬럼 피드)  `single-column-feed`
- contentSignals: text=short; media=balanced; repeat=many; hierarchy=flat
- sizing: fluid
- maturity: mainstream
- evidence: standard
- description: A structure that flows content chronologically in a single column (Material canonical: feed)
- aliases: Timeline Feed, Stream, 피드
- bestFor: Social feeds, timelines, mobile-first
- avoidFor: Catalogs that need simultaneous comparison
- reflow: Stack
- structure: 1 column
- build: Flexbox
- relatedComponents: Card, List, ScrollReveal
- goodWith: F-Pattern, Infinite Scroll / Infinite Canvas

#### Card Grid (카드 그리드)  `card-grid`
- contentSignals: text=short; media=balanced; repeat=many; hierarchy=flat
- sizing: fluid
- maturity: mainstream
- evidence: standard
- description: The most common list structure, which lists uniform cards in a grid (NN/g card component definition)
- aliases: Uniform Card Grid, Card Layout, 카드 레이아웃
- bestFor: Product lists, article indexes, galleries
- avoidFor: Single linear narratives
- reflow: Reflow-Heavy
- build: CSS Grid
- relatedComponents: BaseCard, MediaCard, ElevatedCard
- goodWith: Modular Grid, Aspect-ratio Discipline

#### Masonry Gallery (메이슨리 갤러리)  `masonry-gallery`
- contentSignals: text=micro; media=dominant; repeat=many; hierarchy=flat
- sizing: fluid
- maturity: mainstream
- evidence: standard
- description: A Pinterest-style layout that fills cards of different heights like bricks (CSS Grid Level 3 grid-lanes)
- aliases: Masonry, Grid-lanes, Pinterest-style, 메이슨리
- bestFor: Image galleries, moodboards, portfolios
- avoidFor: Comparisons where item order and alignment matter
- reflow: Reflow-Heavy
- build: CSS Grid, JS
- relatedComponents: MediaCard, Gallery, Lightbox
- goodWith: Native CSS Masonry
- avoidWith: Aspect-ratio Discipline

#### Justified Gallery (저스티파이드 갤러리)  `justified-gallery`
- contentSignals: text=none; media=dominant; repeat=many; hierarchy=flat
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: A photo gallery that keeps the original ratio while matching the height of each row so both ends line up neatly. Unlike a uniform grid that crops ratios by force, its feature is aligning both row ends without cropping photos.
- aliases: Flickr-style Gallery, 저스티파이드
- bestFor: Photo portfolios, image archives
- avoidFor: Text-centered lists
- reflow: Reflow-Heavy
- build: Flexbox, object-fit:cover, JS for row height calculation
- relatedComponents: Image, Gallery, Lightbox
- goodWith: Mosaic / Tile

#### Mosaic / Tile (모자이크 타일)  `mosaic-tile`
- contentSignals: text=micro; media=dominant; repeat=many; hierarchy=two-tier
- sizing: fluid
- maturity: mainstream
- evidence: practice
- description: A layout that fills a surface by packing tiles of different sizes into the grid with no gaps. Unlike Masonry, where every cell is the same, it enlarges certain tiles to span several cells to create strong and weak emphasis.
- aliases: Tile Grid, 타일 그리드
- bestFor: Media galleries, category displays
- avoidFor: Sequential reading content
- reflow: Reflow-Heavy
- build: CSS Grid, grid-column/row:span
- relatedComponents: MediaCard, Image
- goodWith: Bento Grid, Card Grid

## Auth & Utility

The structural archetype of single-purpose pages that handle authentication, conversion and exception situations.

#### Centered Form (중앙 정렬 폼)  `centered-form`
- contentSignals: text=micro; media=none; repeat=single; hierarchy=flat
- sizing: fixed
- maturity: mainstream
- evidence: standard
- description: A focused structure that places only the form in the center of the screen (NN/g single-column form recommendation)
- aliases: Single-column Form, 중앙 폼
- bestFor: Login, signup, single input
- avoidFor: Complex data entry with many fields
- reflow: Stack
- structure: centered card
- build: Flexbox
- relatedComponents: Form, Input, Button, Checkbox
- goodWith: Symmetric Balance, Coming-soon / Teaser

#### Split-screen Auth (분할 인증)  `split-screen-auth`
- contentSignals: text=micro; media=dominant; repeat=single; hierarchy=two-tier
- sizing: hybrid
- maturity: mainstream
- evidence: practice
- description: An authentication screen split into a visual on one side and a form on the other
- aliases: Two-column Auth, 분할 로그인
- bestFor: Logins where brand impression matters
- avoidFor: Minimal, quick entry
- reflow: Stack
- structure: 50-50 split
- build: CSS Grid
- relatedComponents: Form, Input, Image
- goodWith: Split Hero (Text/Visual), Split-screen

#### Empty / Error Page (빈·오류 페이지)  `empty-error-page`
- contentSignals: text=micro; media=accent; repeat=single; hierarchy=flat
- sizing: fixed
- maturity: mainstream
- evidence: standard
- description: A screen that guides empty lists or error situations with an illustration and message and presents a next-action button. Unlike leaving it blank or exposing only an error code, it also gives users a way out of the point where they are stuck.
- aliases: Empty State, 404, 빈 상태
- bestFor: 404, empty lists, permission errors
- avoidFor: Normal content display
- reflow: Stack
- build: Flexbox, place-items:center
- relatedComponents: Empty, Result, Button
- goodWith: Centered Hero
