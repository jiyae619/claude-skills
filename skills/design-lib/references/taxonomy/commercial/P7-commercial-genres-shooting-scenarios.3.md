<!-- source: vibedesignlab.net/dictionary/commercial-photographic-taxonomy v1.0, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Commercial Photographic Taxonomy, Part 7: Commercial genres & shooting scenarios

Shooting scenario bundles that start from the commercial field and asset use and expand into the confirmed atomic keys of P1~P5 and P8

## Lifestyle, Travel & Workplace

Separate daily routines, thresholds of movement and collaboration scenes by purpose.

#### lived-in-home-routine (생활감 있는 홈 루틴)
- commercialGenre: lifestyle-travel-workplace
- commercialUseCase: home lifestyle
- assetRoles: hero, editorial, card
- definition: Scene showing a product or service through real living actions and limited traces rather than a tidied showroom
- visualSignature: One person's routine, objects in use, understated traces of living, movable space
- promptFragment: a lived-in home routine with one credible action and restrained personal traces rather than showroom styling
- bundleKeys: P1:wide-normal 35mm, P2:overcast, P4:medium-shot, P4:layering, P8:custom-set-vs-location-tradeoff
- qaKeys: L1:size-depth-consistency, L1:multiple-object-shadow-logic, L1:camera-angle-internal-consistency
- legacyAliases: staging-furniture-arrangement

#### travel-threshold-story (여행 문턱 스토리)
- commercialGenre: lifestyle-travel-workplace
- commercialUseCase: travel editorial
- assetRoles: hero, editorial
- definition: Shot conveying the anticipation of travel in places where departure and arrival intersect, such as stations, lobbies, doors and platforms
- visualSignature: Traveler and small luggage, direction of travel, entry point of the space, background showing locality
- promptFragment: a travel threshold story at a station, lobby, doorway, or platform with clear movement and local context
- bundleKeys: P1:wide-normal 35mm, P2:soft light, P4:leading-lines, P4:screen-direction-left-to-right, P8:custom-set-vs-location-tradeoff
- qaKeys: L1:line-convergence-accuracy, L1:size-depth-consistency, L1:ground-plane-shadow-mapping

#### workplace-collaboration-editorial (워크플레이스 협업 에디토리얼)
- commercialGenre: lifestyle-travel-workplace
- commercialUseCase: workplace editorial
- assetRoles: feature, editorial
- definition: Scene showing, without exaggeration, two or more people collaborating around real tools and outputs
- visualSignature: Participants in different roles, shared work surface, real tools, readable interaction
- promptFragment: a workplace collaboration editorial centered on real tools, shared work, and distinct participant roles
- bundleKeys: P1:normal 50mm, P2:soft light, P4:layering, P5:matte, P8:set-composition-brand-integration
- qaKeys: L1:occlusion-shadow-accuracy, L1:multiple-object-shadow-logic, L1:size-depth-consistency

## Portrait, Editorial & Culture

Separate profile, environmental portrait, and performance and cultural sites by narrative density.

#### neutral-profile-portrait (중립 프로필 인물)
- commercialGenre: portrait-editorial-culture
- commercialUseCase: profile portrait
- assetRoles: card, editorial
- definition: Profile shot usable in a professional or introductory context without exaggerating the subject's expression and face
- visualSignature: Neutral gaze, natural skin, simple background separation (function), person first
- promptFragment: a neutral profile portrait with specific natural skin, restrained expression, and simple background separation
- bundleKeys: P1:short-tele 85mm, P2:soft light, P4:medium-shot, P5:specular-control, P8:invisible-retouching-standard
- qaKeys: L1:specular-consistency, L1:shadow-falloff-continuity, L1:camera-angle-internal-consistency

#### environmental-maker-portrait (환경형 메이커 인물)
- commercialGenre: portrait-editorial-culture
- commercialUseCase: environmental portrait
- assetRoles: hero, feature
- definition: Environmental portrait that shows the worker, tools and workspace together while centering the person's role and skill
- visualSignature: Person and workbench, a few key tools, real traces of work, spatial depth
- promptFragment: an environmental maker portrait connecting one person, essential tools, and a credible working space
- bundleKeys: P1:wide-normal 35mm, P2:overcast, P4:rule-of-thirds, P4:layering, P8:custom-set-vs-location-tradeoff
- qaKeys: L1:size-depth-consistency, L1:occlusion-shadow-accuracy, L1:multiple-object-shadow-logic

#### culture-performance-editorial (문화·공연 에디토리얼)
- commercialGenre: portrait-editorial-culture
- commercialUseCase: culture editorial
- assetRoles: hero, editorial
- definition: Shot conveying the real action and sense of place of music, publishing, exhibition or performance as a single cultural Editorial image
- visualSignature: One key action, practical lighting of the venue, clear relationship of participants and tools
- promptFragment: a culture and performance editorial built around one real creative action, its tools, and venue context
- bundleKeys: P1:normal 50mm, P2:hard light, P4:layering, P5:satin, P8:set-composition-brand-integration
- qaKeys: L1:single-light-source-consistency, L1:ground-plane-shadow-mapping, L1:camera-angle-internal-consistency

## Jewelry, Watch & Luxury Craft

Separate campaign hero, mechanical detail and the artisan's making process.

#### jewelry-campaign-hero (주얼리 캠페인 히어로)
- commercialGenre: jewelry-watch-luxury-craft
- commercialUseCase: jewelry hero
- assetRoles: hero, product-showcase
- definition: Campaign shot that preserves a gem's form and optical response while giving one wearing or tabletop context
- visualSignature: Gem first, controlled highlights, separation of metal and stone, restrained background
- promptFragment: a jewelry campaign hero with controlled facets, metal reflections, and one restrained wearing or tabletop context
- bundleKeys: P1:short-tele 85mm, P2:hard light, P4:negative-space, P5:facet-capture, P8:accessory-jewelry-coordination
- qaKeys: L1:reflection-angle-law, L1:specular-reflection-position, L1:specular-consistency

#### watch-movement-detail (워치 무브먼트 디테일)
- commercialGenre: jewelry-watch-luxury-craft
- commercialUseCase: mechanism detail
- assetRoles: product-detail, feature
- definition: Watch detail that presents the layers of dial, case, crystal and movement as functional and craft information
- visualSignature: Depth of mechanical layers, differences in metalwork, crystal reflections, legible part relationships
- promptFragment: a watch movement detail with legible mechanical layers, distinct metal finishes, and controlled crystal reflection
- bundleKeys: P1:short-tele 85mm, P2:hard light, P4:close-up, P5:metal-raking, P8:product-cleanup-defect-removal
- qaKeys: L1:reflection-angle-law, L1:glass-refraction-plausibility, L1:specular-reflection-position

#### luxury-craft-process (럭셔리 공예 과정)
- commercialGenre: jewelry-watch-luxury-craft
- commercialUseCase: craft process
- assetRoles: editorial, feature
- definition: Brand craft shot that conveys not only the finished product but also carving, polishing, assembly process and the hands' skill
- visualSignature: Contact of hands and tools, parts in progress, limited appearance of the finished product, real work surface
- promptFragment: a luxury craft process showing one precise hand-tool action, an in-progress component, and restrained finished-product context
- bundleKeys: P1:normal 50mm, P2:soft light, P4:layering, P5:micro-scratches-raking, P8:shooting-timeline
- qaKeys: L1:occlusion-shadow-accuracy, L1:multiple-object-shadow-logic, L1:specular-consistency
