<!-- source: vibedesignlab.net/dictionary/commercial-photographic-taxonomy v1.0, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Commercial Photographic Taxonomy, Part 10: Physical consistency (anti-slop)

Shadow, reflection and Perspective Consistency, Skin Texture (avoid wax/plastic), Tone Avoidance. P1, P2, P5 cross tags

## Skin Texture

#### subsurface-scattering-ratio (SSS 비율 정상화)
- definition: Skin shows surface reflection and internal scattering together, and responds differently by area and lighting
- visualSignature: Translucent warm glow in ears, nose and fingers, natural reflection
- promptFragment: natural skin subsurface scattering, translucent ears
- verification: Probable [C5][C6], fixed ratio claim removed
- status: probable

#### pore-asymmetry-detection (모공 비대칭 탐지)
- definition: Check irregular pore size and spacing that vary by skin area and individual
- visualSignature: Irregular pores, individual flaws
- promptFragment: natural asymmetric pore pattern, individual texture
- verification: pending (gap), Fibonacci pattern and automatic detection rate claims removed
- status: pending-gap

#### macro-magnification-threshold (매크로 정밀도 임계값)
- definition: State in close-up where fine wrinkles, pores and skin tone differences show naturally
- visualSignature: Fine wrinkles, individual pores, skin tone variation
- promptFragment: high-magnification skin texture, every pore visible
- verification: pending (gap), universal PPM threshold claim removed
- status: pending-gap

#### wax-plastic-avoidance (왁스/플라스틱 피부 회피)
- definition: Phenomenon where uniform surface glossy sheen and absent internal scattering make skin look like wax or plastic
- visualSignature: Natural epidermis, mixed surface + internal reflection
- promptFragment: avoid waxy plastic skin, natural translucence
- verification: Probable [C6][C12], fixed reflection ratio claim removed
- status: probable

#### uncanny-valley-pore-pattern (언캐니 밸리: 모공 패턴)
- definition: Phenomenon where pore size and spacing are so uniform that skin looks like a procedural texture
- visualSignature: Irregular pore size and spacing, natural variation
- promptFragment: avoid uniform pore grid, natural irregular spacing
- verification: Probable [C11][C12], automatic detection performance claim removed
- status: probable

#### specular-consistency (스펙큘러 일관성)
- definition: Consistency of highlight position and intensity across the whole face under the same lighting
- visualSignature: Logical highlight placement, clear light source assumption
- promptFragment: consistent specular highlights, single light source
- verification: [C6][C13] 2 sources
- status: confirmed

#### skin-tone-gradient (피부톤 자연 그라데이션)
- definition: Bright face center → gradual darkening toward ears and jawline, no sharp boundaries
- visualSignature: Natural tonal transition, indistinct boundaries
- promptFragment: natural skin tone gradient, soft transition
- verification: Probable [C5][C13]
- status: probable

#### capillary-blood-flow-signals (모세혈관 혈류 신호)
- definition: Pink and red at the ears, cheeks and nose tip, subcutaneous veining, natural variation
- visualSignature: Fine blood-flow color, expression of physiological response
- promptFragment: visible capillaries, natural blood flow flush
- verification: Probable [C5][C14]
- status: probable

## Shadow Physics

#### single-light-source-consistency (단일 광원 일관성)
- definition: Cast shadows under a single key light are compatible with one light source position, accounting for surface direction and light source size
- visualSignature: Consistent shadow direction, clear single light source
- promptFragment: single consistent light source, unified shadow direction
- verification: Confirmed [C3][C15], false C2 and fixed angle tolerance removed
- status: confirmed

#### impossible-shadow-direction (불가능한 그림자 방향)
- canonicalId: cp.impossible-shadow-direction
- relation: diagnostic-reference
- definition: Cast shadow direction is incompatible with the visible motivated light source or conflicts with other shadows in the shared scene
- visualSignature: Inconsistent shadow direction, multiple contradictory light source signals
- promptFragment: correct shadow direction from single source
- verification: Confirmed [C3][C16], false C2 and fixed failure rate removed
- status: confirmed

#### shadow-falloff-continuity (그림자 페이드 연속성)
- definition: Shadow boundary soft→hard natural gradient, no discontinuous breaks
- visualSignature: Soft shadow edges, continuous tone
- promptFragment: smooth shadow falloff, natural gradient transition
- verification: [C3][C15] 2 sources
- status: confirmed

#### ground-plane-shadow-mapping (바닥면 그림자 맵핑)
- definition: Shadow at a subject's base is tangent to the floor, no floating or offset
- visualSignature: Shadow that naturally touches the floor surface
- promptFragment: grounded shadow on floor, contact shadow
- verification: [C3][C17] 2 sources
- status: confirmed

#### multiple-object-shadow-logic (다중 객체 그림자 논리)
- definition: All shadows of multiple objects are consistent with a single light source
- visualSignature: Shadow direction matches across objects, background shadows also unified
- promptFragment: multiple objects unified shadow direction
- verification: [C3][C15] 2 sources
- status: confirmed

#### occlusion-shadow-accuracy (폐색(occlusion) 그림자 정확도)
- definition: When object A occludes object B, the shadow pattern matches the z-depth order
- visualSignature: Accurate occlusion shadows, clear sense of depth
- promptFragment: accurate occlusion shadow, depth-correct
- verification: [C3][C17] 2 sources
- status: confirmed

## Reflection Validation

#### reflection-angle-law (반사각 법칙 준수)
- definition: Smooth surfaces keep a reflection direction matching the incident direction and surface normal, while rough surfaces account for diffuse reflection
- visualSignature: Reflection angle consistency, physics matching light source position
- promptFragment: correct reflection angle, physical law
- verification: [C4][C7][C18] 3 sources
- status: confirmed

#### mirror-surface-camera-environment (거울 표면: 카메라·환경 노출)
- definition: A mirror geometrically plausibly reflects the environment that would actually be visible from the camera position and surface angle
- visualSignature: Environment reflection matching viewpoint and mirror angle, no arbitrary scene composite
- promptFragment: geometrically plausible mirror reflection of the visible environment
- verification: [C4][C7][C19] 3 sources
- status: confirmed

#### glass-refraction-plausibility (유리 굴절 타당성)
- definition: Shifts in the position of objects behind glass must be explainable by wavelength and curvature
- visualSignature: Logical glass Refraction distortion, convincing angles
- promptFragment: glass refraction physically plausible
- verification: [C4][C7] 2 sources
- status: confirmed

#### specular-reflection-position (스펙큘러 반사 위치)
- definition: Highlights appear only near the intersection of the light source, camera and subject normal vectors
- visualSignature: Predictable highlight positions, none in impossible places
- promptFragment: specular highlight physically positioned
- verification: [C4][C7][C18] 3 sources
- status: confirmed
