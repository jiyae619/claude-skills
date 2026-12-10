<!-- source: vibedesignlab.net/dictionary/commercial-photographic-taxonomy v1.0, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Commercial Photographic Taxonomy, Part 4: Composition & Framing (part 1 of 2)

Shot Size, Camera Angle, Aspect Ratio, screen directionality and safety-zone


## B. web editorial shot roles (web editorial shot roles) (continued)

#### hero-copy-safe-shot (카피 안전 히어로 샷)
- definition: Representative cut that lets the product be recognized immediately on the first screen while leaving continuous Negative Space where the headline and CTA will not overlap
- spec: Bundle keys: P4:three-quarter-view · P4:copy-safe-left · P4:wide-shot · P4:safety-zone
- visualSignature: The product is clearly anchored to one side and the opposite side is kept as a copy area of low information density
- promptFragment: a web hero product photograph in three-quarter view, product anchored on the right, broad low-detail negative space on the left for headline and CTA, no object or strong shadow crossing the copy area
- controlClass: semantic-bundle
- commercialUseCase: web hero with copy overlay
- assetRoles: hero, editorial
- bundleKeys: P4:three-quarter-view, P4:copy-safe-left, P4:wide-shot, P4:safety-zone
- qaKeys: L1:camera-angle-internal-consistency, L1:ground-plane-shadow-mapping, L1:size-depth-consistency
- buildInstructions: Place the product in the right third, empty the left half as a simple background, and keep the main shadows outside the copy area.
- allowedChange: The left-right direction can be flipped to match the actual copy position.
- limitations: Copy character count and responsive crops must be checked separately in the actual UI safety-zone after generation.
- validationStatus: illustrative-only
- verification: Probable [C16][C18] · Combination of industry shot lists and hero copy placement practice, before direct bundle verification
- status: probable

#### pdp-primary-shot (PDP 기본 제품 샷)
- definition: Basic cut that neutrally conveys the front information and the overall Silhouette in the first image of a product detail page
- spec: Bundle keys: P4:front-view · P4:medium-shot · P4:eye-level · P4:safety-zone
- visualSignature: The whole product is uncropped and the representative face and outline separate clearly from the background
- promptFragment: a primary product detail page photograph, straight-on front view at eye level, the complete product centered with consistent margin and an unobstructed silhouette
- controlClass: semantic-bundle
- commercialUseCase: PDP primary gallery image
- assetRoles: product-showcase, gallery-primary
- bundleKeys: P4:front-view, P4:medium-shot, P4:eye-level, P4:safety-zone
- qaKeys: L1:camera-angle-internal-consistency, L1:size-depth-consistency, L1:ground-plane-shadow-mapping
- buildInstructions: Align the camera perpendicular to the representative use face and keep the whole product with even outer Negative Space in one frame.
- allowedChange: If the product's representative use face differs from the front, that face can serve as the front reference.
- limitations: A single front cut cannot explain thickness, back or usage context, so supporting gallery cuts are needed.
- validationStatus: illustrative-only
- verification: Probable [C15][C17] · Combination of PDP gallery and multi-angle product photography practice, before direct bundle verification
- status: probable

#### feature-explainer-shot (기능 설명 샷)
- definition: Cut for detail sections that explains, in one frame, the positional relationship between the whole product form and a specific functional part
- spec: Bundle keys: P4:three-quarter-view · P4:medium-shot · P4:rule-of-thirds
- visualSignature: The product's reference form is kept while the functional part to explain sits at the frame's eye-priority point
- promptFragment: a feature explainer product photograph in three-quarter view, complete product form retained, the featured control or mechanism clearly visible at a rule-of-thirds focal point, clean adjacent room for a short annotation
- controlClass: semantic-bundle
- commercialUseCase: feature explanation section
- assetRoles: feature, editorial
- bundleKeys: P4:three-quarter-view, P4:medium-shot, P4:rule-of-thirds
- qaKeys: L1:camera-angle-internal-consistency, L1:size-depth-consistency, L1:occlusion-shadow-accuracy
- buildInstructions: Keep the whole product, choose the 3/4 direction in which the functional part opens up best, and place the function at the intersection opposite the explanatory Negative Space.
- allowedChange: Product direction and the left-right side of the explanatory Negative Space can change depending on the function position.
- limitations: Operating sequence or internal structure may suit a series of images or a diagram better than a single still.
- validationStatus: illustrative-only
- verification: Probable [C16][C17] · Combination of product function shots and PDP image roles, before direct bundle verification
- status: probable

#### detail-proof-shot (디테일 증거 샷)
- definition: Cut that presents the quality evidence needed for purchase decisions, such as material, finish and joints, in close framing
- spec: Bundle keys: P4:close-up · P4:side-profile-view · P4:eye-level
- visualSignature: One material or structural proof occupies most of the frame and the fine surface and boundaries read clearly
- promptFragment: a close-up proof photograph of one product material or construction detail, strict side-profile alignment where relevant, crisp surface texture and edge junctions, no decorative prop obscuring the evidence
- controlClass: semantic-bundle
- commercialUseCase: material and construction proof
- assetRoles: product-detail, feature
- bundleKeys: P4:close-up, P4:side-profile-view, P4:eye-level
- qaKeys: L1:specular-consistency, L1:camera-angle-internal-consistency, L1:shadow-falloff-continuity
- buildInstructions: Select only the one material or joint to prove and shoot close so that surface grain, edges and seams read in the same focal plane.
- allowedChange: Depending on the target to prove, choose the direction (front, side or diagonal) in which the boundary reads best.
- limitations: Close magnification loses the whole product's position, so it must be presented together with the basic product shot.
- validationStatus: illustrative-only
- verification: Probable [C16][C17] · Combination of Close-Up and detail gallery practice, before direct bundle verification
- status: probable

#### collection-grid-shot (컬렉션 그리드 샷)
- definition: List cut with unified shooting conditions so that size and alignment can be compared even when several product cards sit side by side
- spec: Bundle keys: P4:front-view · P4:eye-level · P4:safety-zone
- visualSignature: Product Silhouette and relative size repeat stably with the same background, the same viewpoint and the same Negative Space standard
- promptFragment: a collection grid product photograph, straight-on eye-level view, centered product with repeatable scale, camera height, background, and equal margins for consistent catalog cards
- controlClass: semantic-bundle
- commercialUseCase: collection and catalog grid
- assetRoles: card, catalog
- bundleKeys: P4:front-view, P4:eye-level, P4:safety-zone
- qaKeys: L1:size-depth-consistency, L1:camera-angle-internal-consistency, L1:ground-plane-shadow-mapping
- buildInstructions: Fix the camera height, background, center line, floor line and Negative Space across the whole series and swap only the product.
- allowedChange: Only when the height differences of a product family must be shown can frame occupancy vary, while keeping true relative scale.
- limitations: Auto-cropping each product individually distorts relative size comparison, so a series-wide standard is needed.
- validationStatus: illustrative-only
- verification: Probable [C15][C17] · Combination of catalog consistency and gallery comparison needs, before direct bundle verification
- status: probable

