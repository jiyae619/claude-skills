<!-- source: vibedesignlab.net/dictionary/commercial-photographic-taxonomy v1.0, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Commercial Photographic Taxonomy, Part 7: Commercial genres & shooting scenarios

Shooting scenario bundles that start from the commercial field and asset use and expand into the confirmed atomic keys of P1~P5 and P8

## Production Context

Separate studio, location, aerial and underwater environments, which change production conditions independently of the commercial genre.

#### controlled-studio-production (통제형 스튜디오 프로덕션)
- commercialGenre: production-context
- commercialUseCase: controlled studio
- assetRoles: hero, product-showcase, card
- definition: Studio production condition that fixes light sources, background and subject position repeatably
- visualSignature: Controlled background, repeatable shadows, no external ambient light, clear grounding
- promptFragment: a fully controlled studio production with repeatable lighting, backdrop, subject position, and ground contact
- bundleKeys: P1:normal 50mm, P2:soft light, P4:negative-space, P5:specular-control, P8:custom-set-vs-location-tradeoff
- qaKeys: L1:single-light-source-consistency, L1:ground-plane-shadow-mapping, L1:specular-reflection-position
- legacyAliases: studio-controlled-environment, seamless-background

#### on-location-ambient-production (온로케이션 환경광 프로덕션)
- commercialGenre: production-context
- commercialUseCase: on-location production
- assetRoles: hero, editorial, feature
- definition: Production condition that uses a place's structure, weather, time of day and existing light sources as part of the shooting context
- visualSignature: Real location cues, influence of time of day and weather, natural mix of ambient light
- promptFragment: an on-location production that preserves real architecture, ambient light, weather, and time-of-day context
- bundleKeys: P1:wide-normal 35mm, P2:overcast, P4:layering, P4:wide-shot, P8:custom-set-vs-location-tradeoff
- qaKeys: L1:line-convergence-accuracy, L1:multiple-object-shadow-logic, L1:size-depth-consistency
- legacyAliases: on-location-natural-ambient

#### aerial-context-production (항공 맥락 프로덕션)
- commercialGenre: production-context
- commercialUseCase: aerial context
- assetRoles: hero, editorial
- definition: Aerial shooting condition that explains the scale relationship of terrain, travel routes, architecture or events from above
- visualSignature: Wide terrain coverage, legible routes, clear scale relationship between subject and environment
- promptFragment: an aerial context production showing terrain, route, subject, and infrastructure at a legible shared scale
- bundleKeys: P1:wide-normal 35mm, P2:direct sunlight, P4:wide-shot, P4:leading-lines, P8:source-quality-constraints
- qaKeys: L1:size-depth-consistency, L1:line-convergence-accuracy, L1:camera-angle-internal-consistency
- legacyAliases: drone-aerial-perspective, aerial-aerial-fixed-wing-drone

#### underwater-field-production (수중 필드 프로덕션)
- commercialGenre: production-context
- commercialUseCase: underwater field
- assetRoles: hero, feature
- definition: Shooting that treats underwater color absorption, suspended particles, bubbles and the buoyancy of equipment and subject as real environmental conditions
- visualSignature: Color change with depth, natural suspended matter, bubble direction, buoyancy relationship of equipment and body
- promptFragment: an underwater field production with plausible depth color loss, suspended particles, bubbles, and buoyancy
- bundleKeys: P1:wide-normal 35mm, P2:direct sunlight, P4:wide-shot, P5:caustics-projection, P8:source-quality-constraints
- qaKeys: L1:size-depth-consistency, L1:multiple-object-shadow-logic, L1:camera-angle-internal-consistency
- legacyAliases: underwater-ambient-natural-light
