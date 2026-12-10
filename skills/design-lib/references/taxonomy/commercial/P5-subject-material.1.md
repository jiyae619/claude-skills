<!-- source: vibedesignlab.net/dictionary/commercial-photographic-taxonomy v1.0, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Commercial Photographic Taxonomy, Part 5: Subject & Material

Surface Texture vs form/contour separation (function), metal, glass, liquid, extreme materials, people

## Surface Texture

#### glossy (광택)
- definition: High direct reflection, smooth surface
- visualSignature: Bright specular highlights, sharp reflections
- promptFragment: glossy reflective surface, specular highlights
- verification: [C2][C3][C4] 3 sources
- status: confirmed

#### matte (무광)
- definition: Diffuse reflection, light absorption
- visualSignature: Soft matte finish, no highlights
- promptFragment: matte diffuse finish, no reflections
- verification: [C2][C3][C4] 3 sources
- status: confirmed

#### satin (새틴)
- definition: Medium reflection, fine texture
- visualSignature: Soft diffusion + weak specular
- promptFragment: satin semi-gloss, soft texture
- verification: [C2][C3] 2 sources
- status: confirmed

## Material-Specific Lighting

#### metal-raking (금속 래킹 라이트)
- definition: Dramatize scratches and surface patterns with 5-20° low-angle side light
- visualSignature: Scratches, vertical reflection streaks, extreme light-dark contrast
- promptFragment: metal raking light, micro-scratches visible
- verification: [C5][C8] 2 sources
- status: confirmed

#### glass-backlighting (유리 백라이팅)
- definition: Back light with key light raised 30-50% to dramatize transparency and Refraction
- visualSignature: Bright transparency, Refraction rainbow, glowing edges
- promptFragment: glass backlighting, refraction glow
- verification: [C7][C9] 2 sources
- status: confirmed

#### skin-subsurface-scattering (인물 SSS)
- definition: Scattering in skin-like Translucent Material, where light travels beneath the surface and exits at a different point
- visualSignature: Translucent warm glow in ears, nose and fingers
- promptFragment: skin subsurface scattering, translucent ears
- verification: Probable [C10], fixed scattering ratio claim removed
- status: probable

#### fabric-layered-3point (직물 3점 조명)
- definition: 45° key + symmetric Side Light (45°) + 20~30% back light to dramatize the weave
- visualSignature: Three-dimensional weave pattern, visible fiber direction
- promptFragment: fabric 3-point layered lighting, weave texture
- verification: [C5][C22] 2 sources
- status: confirmed

## Reflection Management

#### specular-control (스펙큘러 제어)
- definition: Angle of reflection = angle of incidence; control direction to place reflections
- visualSignature: Precise reflection placement, predictable highlights
- promptFragment: controlled specular angle, directed highlights
- verification: [C6][C7] 2 sources
- status: confirmed

#### diffuse-softening (확산 연화)
- definition: Convert direct reflection into diffused light with diffusers and a white box
- visualSignature: Soft shadowless highlights, stage-like softness
- promptFragment: diffuse soft-box, shadow-free highlights
- verification: [C6][C7][C8] 3 sources
- status: confirmed

#### polarization-filter (편광 필터)
- canonicalId: cp.polarizer
- relation: cross-reference
- definition: Shooting technique that reduces specific reflections on non-metallic surfaces by adjusting the polarization direction
- visualSignature: Reduces glare on glass and water surfaces, increases visibility of inner color and texture
- promptFragment: reduced glare on nonmetal surfaces, clearer color beneath reflections
- verification: Probable [C9], universal reduction rate claim removed
- status: probable

## Translucency & Refraction

#### glass-wavelength (유리 파장 분산)
- definition: Induce Chromatic Aberration through wavelength-dependent refractive index differences (rainbow)
- visualSignature: Refractive color dispersion, prism rainbow
- promptFragment: glass prism refraction, rainbow dispersion
- verification: [C11] Physics
- status: probable

#### liquid-surface-tension (액체 표면장력)
- definition: Dynamic reflection from water surface curvature and changing reflection angles
- visualSignature: Ripple reflections, water surface curvature
- promptFragment: liquid surface tension, ripple reflections
- verification: [C12] Liquid physics
- status: probable

#### caustics-projection (광학 반사 패턴)
- definition: "Wave-pattern shadow" projected onto the floor by depth and curved-surface Refraction
- visualSignature: Wave-shaped shading pattern, underwater optics
- promptFragment: caustic light patterns, refraction shadows
- verification: [C12][C23] 2 sources
- status: confirmed

## Extreme Cases

#### black-on-black (검은색 위의 검은색)
- definition: Control extremely low brightness differences, tone separation (>5 stop lighting ratio)
- visualSignature: Subtle form within a black Silhouette, 0~20% tone
- promptFragment: black-on-black extreme contrast control
- verification: [C13] Extreme shooting
- status: probable

#### white-on-white (흰색 위의 흰색)
- definition: Maintain extremely high brightness, avoid exposure clipping, tone separation
- visualSignature: Extremely fine tone within a white Silhouette, 99~100%
- promptFragment: white-on-white high key preservation
- verification: [C13] Extreme shooting
- status: probable

#### mirror-surface (거울 표면)
- definition: Perfect reflection, camera, lighting and the entire shooting environment exposed
- visualSignature: Background perfectly reflected, camera appears as an inverted image
- promptFragment: mirror surface, perfect reflection
- verification: [C14] Special shooting
- status: probable

## Skin Rendering

#### pore-detail-macro (모공 디테일 매크로)
- definition: Expression in close-up where skin pores, fine wrinkles and skin tone differences show naturally
- visualSignature: Individual pores, fine texture, natural imperfections
- promptFragment: close-up skin texture, individual pores and fine lines
- verification: pending (gap), universal PPM threshold claim removed
- status: pending-gap

#### waxy-skin-avoidance (왁스 피부 회피)
- definition: Avoid the waxy look of skin caused by uniform glossy sheen and excessive surface smoothing
- visualSignature: Natural epidermis, mixed surface + internal reflection
- promptFragment: avoid waxy plastic skin, natural translucence
- verification: Probable [C11][C16], fixed reflection ratio claim removed
- status: probable

## Food Styling

#### steam-effect-window (스팀 효과 윈도우)
- definition: Shoot within 90 seconds after plating, after which condensation forms and steam disappears
- visualSignature: Rising steam, conveys food warmth
- promptFragment: steam effect, 90-second capture window
- verification: [C17][C18] 2 sources
- status: confirmed

#### raking-light-crumb (래킹 라이트 빵가루)
- definition: Dramatize cracked texture with a side light at 90° to the camera
- visualSignature: Vertical texture streaks, implies freshness
- promptFragment: raking light for crumb texture
- verification: [C17][C18] 2 sources
- status: confirmed

## Jewelry & Metal

#### facet-capture (면(facet) 포착)
- definition: Highlight each gemstone facet with its own lighting angle
- visualSignature: Sparkle on every facet, polyhedral depth
- promptFragment: facet-specific lighting, multi-angle sparkle
- verification: [C19][C20] 2 sources
- status: confirmed

#### micro-scratches-raking (미세 스크래치 래킹)
- definition: 5-20° low-angle side light, shows metal aging over time
- visualSignature: Vertical scratch streaks, signs of use
- promptFragment: micro-scratches, aged patina
- verification: [C8][C20] 2 sources
- status: confirmed
