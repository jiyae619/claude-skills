<!-- source: vibedesignlab.net/dictionary/commercial-photographic-taxonomy v1.0, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Commercial Photographic Taxonomy, Part 4: Composition & Framing (part 2 of 2)

## B. web editorial shot roles (web editorial shot roles) (continued)

#### scale-in-context-shot (맥락 속 스케일 샷)
- definition: Cut that explains real size and place of use by showing a hand, furniture, body or familiar surrounding object together
- spec: Bundle keys: P4:wide-shot · P4:eye-level · P4:layering
- visualSignature: The product and a reliable scale cue compare naturally in the same spatial plane
- promptFragment: a scale-in-context product photograph at a natural eye-level distance, the complete product shown beside a familiar real-world size reference in the same spatial plane, believable use context and proportions
- controlClass: semantic-bundle
- commercialUseCase: product scale and use context
- assetRoles: editorial, context
- bundleKeys: P4:wide-shot, P4:eye-level, P4:layering
- qaKeys: L1:size-depth-consistency, L1:occlusion-shadow-accuracy, L1:ground-plane-shadow-mapping
- buildInstructions: Place the product and a familiar scale cue on the same floor plane at a similar camera distance and include the whole usage context.
- allowedChange: Depending on the product family, choose the most familiar scale cue among hand, body, furniture and storage space.
- limitations: A cue at a different perspective distance distorts the size comparison, so it must sit in the same spatial plane as the product.
- validationStatus: illustrative-only
- verification: Probable [C17] · Translates the PDP in-scale image requirement into composition atoms, before direct bundle verification
- status: probable

#### product-angle-sequence (제품 다각도 시퀀스)
- definition: Gallery set that explains the product form completely by linking front, 3/4, side and back at the same height and size
- spec: Bundle keys: P4:front-view · P4:three-quarter-view · P4:side-profile-view · P4:rear-view · P4:safety-zone
- visualSignature: Continuous images from four directions with the product center, frame occupancy, horizon and lighting fixed
- promptFragment: a four-image product angle sequence with matched scale, camera height, lighting, background, and margins: straight-on front view, three-quarter view, strict side-profile view, and straight-on rear view
- controlClass: semantic-bundle
- commercialUseCase: PDP multi-angle gallery sequence
- assetRoles: gallery-sequence, product-showcase
- bundleKeys: P4:front-view, P4:three-quarter-view, P4:side-profile-view, P4:rear-view, P4:safety-zone
- qaKeys: L1:camera-angle-internal-consistency, L1:size-depth-consistency, L1:single-light-source-consistency
- buildInstructions: Fix the product center and frame occupancy and move only the product or the camera in set directions, producing the four frames individually.
- allowedChange: Top or bottom views can be added depending on the product structure, but the visual standard of the four base directions is kept.
- limitations: A single generation result can only illustrate the sequence concept; production assets must be made as separate frames of the same product.
- validationStatus: illustrative-only
- verification: Probable [C15][C16][C17] · Combination of multi-angle shooting and PDP gallery needs, before direct bundle verification
- status: probable
