<!-- source: vibedesignlab.net/dictionary/layout-taxonomy v0.4, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Layout Taxonomy, Part 6: Structural variation, surface pairing (part 2 of 2)

## Container & Grid Pairing Styles (continued)

#### Media-backed Surfaces (미디어 배경면)  `media-backed-surfaces`
- maturity: mainstream
- evidence: standard
- description: A pairing style in which an image or video fills a background layer behind the foreground content within a single container. Unlike a layout pattern that places media in an adjacent cell, it composites background and content in the same box, and does not rely on the background media alone to convey information.
- aliases: Image-backed Containers, Video-backed Surface, 미디어 배경 컨테이너
- bestFor: Heroes, work introductions, campaigns, short action areas over media
- avoidFor: Long body text, detailed comparison, accessibility-sensitive screens where background contrast is hard to predict
- build: background-image, background-size:cover, background-position, object-fit:cover
- relatedComponents: MediaCard, Image, VideoBackground, FullBleed
- goodWith: Full-bleed Hero, Overlay Hero, Video / Animated Hero, Contrast Scrim
- avoidWith: Comparison Table, Documentation Layout

#### Contrast Scrim (대비 스크림)  `contrast-scrim`
- maturity: emerging
- evidence: practice
- description: A pairing style that places a localized semi-transparent veil between media and foreground content to secure reading contrast.
- aliases: Media Veil, Contrast Overlay, 대비 베일
- bestFor: Image heroes, video cards, short copy over dark backgrounds
- avoidFor: Flat backgrounds that are sufficient without a scrim, and long body text
- build: linear-gradient, pseudo-element, pointer-events:none, contrast token
- relatedComponents: MediaCard, Box
- goodWith: Media-backed Surfaces, Full-bleed Hero
- avoidWith: Seamless Surface Continuity

#### Translucent Backdrop Surfaces (반투명 배경 투과면)  `translucent-backdrop-surfaces`
- maturity: emerging
- evidence: standard
- description: A pairing style in which a partially transparent foreground container shows and blurs the plane behind it with backdrop-filter. Unlike simple opacity or color blending, the effect works only when real content sits behind it, and it needs an opaque fallback for contrast and reduced-transparency environments.
- aliases: Backdrop Material, Blurred Translucent Surface, 반투명 블러 면
- bestFor: Limited tools, navigation and status panels over media or canvas
- avoidFor: Long body text, many nested panels, screens where contrast cannot be reliably secured
- build: background:rgba(), backdrop-filter:blur(), -webkit-backdrop-filter, @media (prefers-reduced-transparency), opaque fallback
- relatedComponents: Sheet, Box
- goodWith: Overlay Regions, Full-bleed Hero, Supporting Pane
- avoidWith: Article / Long-read, Comparison Table

#### Masked Surface (마스크 표면)  `masked-surface`
- maturity: emerging
- evidence: practice
- description: A pairing style that empties part of a container surface with an alpha mask so the background behind it is actually revealed.
- aliases: Cutout Surface, Alpha-masked Container, 절개 표면
- bestFor: Limited decorative surfaces in exhibitions, portfolios and brand heroes
- avoidFor: Screens such as forms, tables and documents where boundaries and hit areas must be predictable
- build: mask-image, -webkit-mask-image, background-layer, fallback
- relatedComponents: Box, Image
- goodWith: Media-dominant Regions, Full-bleed Hero
- avoidWith: Comparison Table

### Canvas and Media Treatment

#### Chromatic Field Substrate (색면 바탕)  `chromatic-field-substrate`
- maturity: emerging
- evidence: practice
- description: A pairing style that binds a page or large region into one strong color field or tint field and places content surfaces on top of it. Unlike a simple background-color token, the color field becomes the page's main surface and determines content contrast and boundaries together.
- aliases: Color Field Surface, Chromatic Canvas, 색상 필드
- bestFor: Editorial posters, campaigns, art-direction pages, screens centered on short messages
- avoidFor: Long body text, small data tables, high-density work screens sensitive to color contrast
- build: background-color, background-image:linear-gradient(), color-scheme, contrast-safe foreground, forced-colors fallback
- relatedComponents: Box, Container, Typography
- goodWith: Seamless Surface Continuity, Media-dominant Regions, Full-bleed Hero
- avoidWith: Dashboard / Analytics Grid, Documentation Layout

#### Unframed Media Surfaces (비프레임 미디어 면)  `unframed-media-surfaces`
- maturity: emerging
- evidence: practice
- description: A pairing style in which an image or video sits on a shared ground as an independent surface object, without a card outline, shadow or fixed panel background. It is not simply a card with the border removed: the media itself is read as the boundary unit, and the surrounding Negative Space becomes the separation signal.
- aliases: Frameless Media, Floating Media Objects, 무테 미디어
- bestFor: Photography journals, portfolios, exhibition listings, visual archives
- avoidFor: Comparison and management screens that must instantly distinguish each item's state and operation scope
- build: border:0, box-shadow:none, background:transparent, object-fit:cover, gap, aspect-ratio
- relatedComponents: Image, MediaCard, Box
- goodWith: Seamless Surface Continuity, Textured Substrate, Masonry Gallery
- avoidWith: Outlined Containers, Comparison Table

#### Inset Canvas Frame (인셋 캔버스 프레임)  `inset-canvas-frame`
- maturity: emerging
- evidence: practice
- description: A pairing style that separates the ground outside the browser or page from the inner content canvas, placing the inner page within the full screen like a sheet of paper, a board or a sheet. It defines the relationship between the whole canvas and the outer space, not the border of inner cards.
- aliases: Framed Page Canvas, Inset Sheet, 인셋 페이지
- bestFor: Product catalogs, exhibition-style showcases, editorial layouts, canvas-centric landing pages
- avoidFor: Full-width immersive heroes, mobile-first forms, app shells that must run continuously to the screen edge
- build: max-width, margin-inline:auto, background, padding, box-shadow or border, body background, overflow:clip
- relatedComponents: Container, Box, Grid
- goodWith: Exposed Grid Framing, Tonal Surface Separation, Uniform Card Grid
- avoidWith: Full-Bleed Content, Seamless Surface Continuity
