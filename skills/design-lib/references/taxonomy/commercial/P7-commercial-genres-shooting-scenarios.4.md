<!-- source: vibedesignlab.net/dictionary/commercial-photographic-taxonomy v1.0, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Commercial Photographic Taxonomy, Part 7: Commercial genres & shooting scenarios

Shooting scenario bundles that start from the commercial field and asset use and expand into the confirmed atomic keys of P1~P5 and P8

## Documentary, Maker & Process

Separate production sites, repair processes, and the origin and transformation of materials as different documentation purposes.

#### workshop-process-documentary (워크숍 과정 다큐멘터리)
- commercialGenre: documentary-maker-process
- commercialUseCase: making process
- assetRoles: editorial, feature
- definition: Production documentary that records the workspace, tools, worker and work in progress around a single process
- visualSignature: Start and result of one process, hands and tools, real traces of work, on-site lighting
- promptFragment: a workshop process documentary centered on one real making step, its tools, and the in-progress result
- bundleKeys: P1:wide-normal 35mm, P2:overcast, P4:layering, P5:matte, P8:shooting-timeline
- qaKeys: L1:occlusion-shadow-accuracy, L1:size-depth-consistency, L1:multiple-object-shadow-logic

#### repair-disassembly-story (수리·분해 스토리)
- commercialGenre: documentary-maker-process
- commercialUseCase: repair story
- assetRoles: feature, product-detail
- definition: Shot explaining repairability and product lifespan through disassembly order, replacement parts and the relationship of tools and hands
- visualSignature: Order of separated parts, main body position fixed, one repair motion, part scale
- promptFragment: a repair and disassembly story with ordered components, one service action, and a fixed main product footprint
- bundleKeys: P1:normal 50mm, P2:soft light, P4:layering, P5:metal-raking, P8:eco-conscious-sustainable
- qaKeys: L1:size-depth-consistency, L1:occlusion-shadow-accuracy, L1:camera-angle-internal-consistency

#### provenance-material-process (소재 출처·공정 기록)
- commercialGenre: documentary-maker-process
- commercialUseCase: material provenance
- assetRoles: editorial, product-detail
- definition: Documentation shot that connects raw material, intermediate processing state and finished surface to show a material's origin and transformation
- visualSignature: Three-stage material states, consistent scale, surface differences, process order
- promptFragment: a material provenance process connecting raw material, an intermediate state, and the finished surface
- bundleKeys: P1:normal 50mm, P2:hard light, P4:rule-of-thirds, P5:micro-scratches-raking, P8:eco-conscious-sustainable
- qaKeys: L1:size-depth-consistency, L1:specular-consistency, L1:single-light-source-consistency

## Sports & Outdoor

Separate performance movement, on-site equipment use and short outdoor stay experiences.

#### athlete-performance-action (선수 퍼포먼스 액션)
- commercialGenre: sports-outdoor
- commercialUseCase: performance campaign
- assetRoles: hero, editorial
- definition: Performance shot centered on one athlete and one key movement that makes posture, equipment and direction of travel legible
- visualSignature: Clear movement phase, contact of equipment and body, direction of travel, real ground response
- promptFragment: an athlete performance action centered on one readable movement, equipment contact, and clear travel direction
- bundleKeys: P1:telephoto 135mm, P2:direct sunlight, P4:screen-direction-left-to-right, P4:wide-shot, P8:wardrobe-coordination-fit
- qaKeys: L1:ground-plane-shadow-mapping, L1:camera-angle-internal-consistency, L1:size-depth-consistency

#### outdoor-gear-field-use (아웃도어 장비 현장 사용)
- commercialGenre: sports-outdoor
- commercialUseCase: field-use feature
- assetRoles: feature, product-showcase
- definition: On-site shot showing how clothing, shoes, bags or equipment actually work in weather and terrain
- visualSignature: Part of the equipment in use, terrain contact, weather cues, one motion that explains the function
- promptFragment: an outdoor gear field-use photograph showing one functional action, terrain contact, and credible weather context
- bundleKeys: P1:wide-normal 35mm, P2:overcast, P4:rule-of-thirds, P5:fabric-layered-3point, P8:eco-conscious-sustainable
- qaKeys: L1:ground-plane-shadow-mapping, L1:multiple-object-shadow-logic, L1:occlusion-shadow-accuracy

#### microadventure-camp-story (마이크로어드벤처 캠프 스토리)
- commercialGenre: sports-outdoor
- commercialUseCase: outdoor lifestyle
- assetRoles: hero, editorial, card
- definition: Shot showing the relationship of gear arrangement, meals, transport and people as a living scene in a nearby outdoor stay
- visualSignature: Small camp structure, one user, means of transport, equipment actually in use
- promptFragment: a microadventure camp story with one user, a compact shelter, transport, and gear in active use
- bundleKeys: P1:wide-normal 35mm, P2:soft light, P4:layering, P4:wide-shot, P8:custom-set-vs-location-tradeoff
- qaKeys: L1:size-depth-consistency, L1:multiple-object-shadow-logic, L1:line-convergence-accuracy

## Conceptual Staged Production

Separate modular sets, miniature worlds and controlled-metaphor-still-life.

#### modular-set-campaign (모듈형 세트 캠페인)
- commercialGenre: conceptual-staged-production
- commercialUseCase: modular campaign set
- assetRoles: hero, editorial
- definition: Shot that uses rearrangeable frames, panels and platforms to build a campaign world expandable into many assets
- visualSignature: Repeating modules, clear assembly logic, fixed center of product or person, variable background
- promptFragment: a modular campaign set with visible reconfiguration logic, repeated structural elements, and one fixed hero subject
- bundleKeys: P1:normal 50mm, P2:soft light, P4:frame-within-frame, P5:matte, P8:modular-construction-reconfiguration
- qaKeys: L1:size-depth-consistency, L1:ground-plane-shadow-mapping, L1:camera-angle-internal-consistency

#### miniature-world-composite (미니어처 월드 합성)
- commercialGenre: conceptual-staged-production
- commercialUseCase: miniature composite
- assetRoles: hero, feature
- definition: Staged shot that combines a physical product with a scaled-down environment while deliberately keeping size, shadow and perspective relationships legible
- visualSignature: Clear scale relationship between product and miniature background, consistent vanishing point, contact shadow
- promptFragment: a miniature-world composite with a deliberate product-to-environment scale relationship and coherent perspective
- bundleKeys: P1:normal 50mm, P2:hard light, P4:perspective-exaggeration, P5:matte, P8:real-vs-miniature-decision
- qaKeys: L1:size-depth-consistency, L1:vanishing-point-alignment, L1:ground-plane-shadow-mapping

#### controlled-metaphor-still-life (통제된 은유 정물)
- commercialGenre: conceptual-staged-production
- commercialUseCase: conceptual still life
- assetRoles: hero, card
- definition: Conceptual still life that connects a product and two or three symbolic objects within one physically possible scene
- visualSignature: Single product, limited symbolic objects, clear relationship, no excessive decoration
- promptFragment: a controlled metaphor still life connecting one product with two or three physically plausible symbolic objects
- bundleKeys: P1:normal 50mm, P2:hard light, P4:negative-space, P5:specular-control, P8:set-composition-brand-integration
- qaKeys: L1:multiple-object-shadow-logic, L1:reflection-angle-law, L1:occlusion-shadow-accuracy
