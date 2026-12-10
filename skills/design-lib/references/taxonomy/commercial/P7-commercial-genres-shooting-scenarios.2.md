<!-- source: vibedesignlab.net/dictionary/commercial-photographic-taxonomy v1.0, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Commercial Photographic Taxonomy, Part 7: Commercial genres & shooting scenarios

Shooting scenario bundles that start from the commercial field and asset use and expand into the confirmed atomic keys of P1~P5 and P8

## Beauty, Skin & Hair

Separate usage ritual, color catalog and skin/scalp evidence detail.

#### skincare-ritual-editorial (스킨케어 리추얼 에디토리얼)
- commercialGenre: beauty-skin-hair
- commercialUseCase: skincare ritual
- assetRoles: hero, editorial
- definition: Shot that shows product-skin contact in one clear usage motion while preserving real skin texture
- visualSignature: Natural contact between hand and face, living skin, cues of product viscosity and amount used
- promptFragment: a skincare ritual editorial with one clear application gesture and natural, specific skin texture
- bundleKeys: P1:short-tele 85mm, P2:soft light, P4:close-up, P5:specular-control, P8:invisible-retouching-standard
- qaKeys: L1:specular-consistency, L1:shadow-falloff-continuity, L1:camera-angle-internal-consistency

#### color-swatch-catalog (컬러 스와치 카탈로그)
- commercialGenre: beauty-skin-hair
- commercialUseCase: shade catalog
- assetRoles: product-showcase, card
- definition: Sales swatch system that compares lip, eye and nail colors under identical conditions and reads even texture differences
- visualSignature: Same-size swatches, neutral background, color and gloss differences, regular comparison arrangement
- promptFragment: a calibrated beauty shade catalog with equally presented swatches and legible finish differences
- bundleKeys: P1:normal 50mm, P2:soft light, P4:rule-of-thirds, P5:matte, P8:style-guide-documentation
- qaKeys: L1:single-light-source-consistency, L1:specular-consistency, L1:size-depth-consistency
- legacyAliases: swatch-photography-flat-lay, color-accuracy-standard-lighting

#### hair-scalp-evidence-detail (헤어·두피 증거 디테일)
- commercialGenre: beauty-skin-hair
- commercialUseCase: evidence detail
- assetRoles: product-detail, feature
- definition: Evidence-focused shot that checks hair density, parting, scalp surface and product application area without exaggeration
- visualSignature: Legibility of parting and hair roots, limited application area, non-uniform real surface
- promptFragment: a hair and scalp evidence detail with legible roots, parting, and realistic surface variation
- bundleKeys: P1:short-tele 85mm, P2:hard light, P4:close-up, P5:specular-control, P8:source-quality-constraints
- qaKeys: L1:specular-consistency, L1:shadow-falloff-continuity, L1:camera-angle-internal-consistency

## Automotive & Mobility

Separate launch design, real movement context, and interior CMF and interface.

#### studio-vehicle-launch (스튜디오 차량 출시)
- commercialGenre: automotive-mobility
- commercialUseCase: vehicle launch
- assetRoles: hero, product-showcase
- definition: Launch shot that conveys a new car's signature design while preserving body proportions and surface continuity
- visualSignature: Overall body proportions, continuous highlights, natural grounding of wheels and glass
- promptFragment: a studio vehicle launch photograph with preserved body geometry and continuous reflections across paint and glass
- bundleKeys: P1:short-tele 85mm, P2:soft light, P4:low-angle, P5:glossy, P5:specular-control, P8:product-cleanup-defect-removal
- qaKeys: L1:reflection-angle-law, L1:specular-reflection-position, L1:ground-plane-shadow-mapping
- legacyAliases: overhead-diffusion-silk-20x20, three-quarter-frame-badge-display, circular-polarizer-65-75pct

#### road-use-lifestyle (도로 사용 라이프스타일)
- commercialGenre: automotive-mobility
- commercialUseCase: mobility lifestyle
- assetRoles: hero, editorial
- definition: Shot showing what everyday role a vehicle or small mobility device plays in real movement and parking contexts
- visualSignature: Travel route, one motion of the driver or user, scale relationship between environment and vehicle
- promptFragment: a mobility lifestyle photograph showing one believable travel or stopover use case in its real environment
- bundleKeys: P1:wide-normal 35mm, P2:overcast, P4:leading-lines, P5:satin, P8:custom-set-vs-location-tradeoff
- qaKeys: L1:size-depth-consistency, L1:line-convergence-accuracy, L1:multiple-object-shadow-logic

#### cockpit-cmf-detail (콕핏 CMF 디테일)
- commercialGenre: automotive-mobility
- commercialUseCase: interior feature
- assetRoles: product-detail, feature
- definition: Interior detail that presents surface differences of the dashboard, controls, panels and recycled materials as functional information
- visualSignature: Relationship of fingers and controls, distinction of metal, fabric and composite, glass reflection control
- promptFragment: an automotive cockpit CMF detail with legible controls and distinct metal, textile, composite, and glass responses
- bundleKeys: P1:normal 50mm, P2:hard light, P4:close-up, P5:metal-raking, P8:eco-conscious-sustainable
- qaKeys: L1:reflection-angle-law, L1:specular-consistency, L1:camera-angle-internal-consistency

## Architecture, Interior & Retail

Separate exterior context, spatial experience and assemblable retail systems.

#### exterior-context-hero (건축 외부 맥락 히어로)
- commercialGenre: architecture-interior-retail
- commercialUseCase: exterior context
- assetRoles: hero, editorial
- definition: Exterior hero shot showing not only a building's facade but also its approach path, surrounding scale and use
- visualSignature: Converging structural lines, clear entry circulation, proportion of building to surroundings
- promptFragment: an architectural exterior hero showing approach, neighborhood scale, and the building's primary use
- bundleKeys: P1:wide-normal 35mm, P2:direct sunlight, P4:leading-lines, P4:wide-shot, P8:custom-set-vs-location-tradeoff
- qaKeys: L1:line-convergence-accuracy, L1:vanishing-point-alignment, L1:size-depth-consistency
- legacyAliases: leading-lines-pathway, golden-hour-window-glow

#### hospitality-interior-story (호스피탈리티 인테리어 스토리)
- commercialGenre: architecture-interior-retail
- commercialUseCase: interior experience
- assetRoles: hero, feature
- definition: Interior shot conveying the real experience of a space through seating, service points, materials and movement flow
- visualSignature: Foreground and background spatial layers, service focal point, circulation usable by people
- promptFragment: a hospitality interior story with layered seating, a clear service point, and believable circulation
- bundleKeys: P1:wide-normal 35mm, P2:soft light, P4:layering, P4:frame-within-frame, P8:set-composition-brand-integration
- qaKeys: L1:line-convergence-accuracy, L1:occlusion-shadow-accuracy, L1:multiple-object-shadow-logic
- legacyAliases: one-point-perspective-symmetry

#### retail-system-documentation (리테일 시스템 기록)
- commercialGenre: architecture-interior-retail
- commercialUseCase: retail system feature
- assetRoles: feature, product-showcase
- definition: Retail-system-documentation shot that explains display, modules, assembly method and reconfigurability at a glance
- visualSignature: Repeating modules, joints, separation of goods and structure, expandable arrangement
- promptFragment: a retail system documentation photograph showing modular bays, connections, and reconfiguration logic
- bundleKeys: P1:normal 50mm, P2:overcast, P4:rule-of-thirds, P5:matte, P8:modular-construction-reconfiguration
- qaKeys: L1:size-depth-consistency, L1:camera-angle-internal-consistency, L1:ground-plane-shadow-mapping
