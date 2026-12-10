<!-- source: vibedesignlab.net/dictionary/commercial-photographic-taxonomy v1.0, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Commercial Photographic Taxonomy, Part 2: Lighting

Three-way split of light source attributes (brightness, color, contrast), physical parameters, Reflection Management (Family of Angles), role-based lights, lighting ratio

## Visual signatures by modifier

#### softbox (소프트박스)
- definition: A diffuser enlarges the source area. Softness is controlled by size and distance
- spec: If distance > size it hardens (hardens beyond 2')
- visualSignature: Square catchlight, soft shadows
- promptFragment: softbox, soft directional light, rectangular catchlight
- verification: Probable (B) [C10]
- status: probable

#### octabox (옥타박스)
- definition: Large octagonal softbox. Natural round catchlight
- spec: Large = strong wrap
- visualSignature: Round catchlight, strong wrap
- promptFragment: octabox, large soft wraparound light, round catchlight
- verification: Probable (B) [C24]
- status: probable

#### strip box / strip softbox (스트립 박스)
- definition: Narrow, long softbox. For side, edge and hair lighting
- spec: pending
- visualSignature: Long narrow highlight band
- promptFragment: strip softbox, long narrow highlight
- verification: pending
- status: pending-pool

#### beauty dish (뷰티 디시)
- definition: Hardness between soft and hard. Wraps less than an octabox
- spec: Distinct shadows, wide contrast range
- visualSignature: Glistening mid contrast, distinct shadows
- promptFragment: beauty dish, punchy mid-contrast, distinct shadow
- verification: Probable (B) [C24]
- status: probable

#### umbrella (엄브렐러)
- definition: Reflective/transmissive diffusion. Broad, low-control softness
- spec: pending(shoot-through vs reflective)
- visualSignature: Widely spread softness, a lot of spill
- promptFragment: umbrella light, broad soft spread
- verification: pending
- status: pending-pool

#### honeycomb grid (허니콤 그리드)
- definition: Narrows the beam angle. Elegant edge gradient
- spec: pending (in degrees)
- visualSignature: Round spot that falls off softly
- promptFragment: grid spot, soft-edged pool of light
- verification: Probable (B) [C22]
- status: probable

#### egg crate (에그크레이트)
- definition: Front grid on a softbox. Narrows the beam and reduces spill
- spec: pending
- visualSignature: Soft light with strengthened directionality
- promptFragment: egg crate grid controlling spill
- verification: Probable (B) [C23]
- status: probable

#### snoot (스누트)
- definition: Tube-shaped narrow beam. The longer, the tighter
- spec: 6/8/12 inch, abrupt edge falloff
- visualSignature: Small, abruptly cut-off round spot
- promptFragment: snoot, tight spotlight, abrupt edge falloff
- verification: Probable (B) [C22]
- status: probable

#### barn doors (반돌)
- definition: Front metal flaps shape and block the beam
- spec: pending
- visualSignature: Light cut off with a straight edge
- promptFragment: barn doors shaping the beam
- verification: Probable (B) [C23]
- status: probable

#### flag / gobo (플래그·고보)
- definition: Partial blocking. Prevents flare, limits diffusion, shields the background
- spec: pending
- visualSignature: Local blocking of light, partial shadow
- promptFragment: flag blocking spill, controlled shadow
- verification: Probable (B) [C22][C23]
- status: probable

#### negative fill (네거티브 필)
- definition: Black surface (duvetyne, V-flat) absorbs light and strengthens shadows
- spec: pending
- visualSignature: Deepens shadow on one side, emphasizes dimensionality
- promptFragment: negative fill deepening one-side shadow
- verification: Probable (B) [C23]
- status: probable

#### scrim (스크림)
- definition: Wire mesh. Quality unchanged, only intensity reduced (may be disproved)
- spec: Intensity reduction only
- visualSignature: Only brightness drops
- promptFragment: scrim reducing intensity
- verification: Probable (B) [C23], definition needs re-verification
- status: probable

#### silk (실크)
- definition: Large diffusion fabric. Spreads light softly and widely
- spec: pending
- visualSignature: Wide soft diffusion
- promptFragment: silk diffusion, broad soft light
- verification: Probable (B) [C23]
- status: probable

#### cookie / cucoloris (쿠키·쿠컬로리스)
- definition: Random cutout plate. Dappled pattern like light through leaves
- spec: pending
- visualSignature: Dappled shadow pattern
- promptFragment: cucoloris, dappled leafy shadow pattern
- verification: Probable (B) [C23]
- status: probable

#### fresnel (프레넬)
- definition: Lens fixture with focus adjustment (spot↔flood). Soft, even beam
- spec: pending
- visualSignature: Even beam with adjustable focus
- promptFragment: fresnel focusable even beam
- verification: pending
- status: pending-pool

#### open face (오픈 페이스)
- definition: Fixture without a lens. Hard, less controlled beam
- spec: pending
- visualSignature: Rough directional beam
- promptFragment: open-face light, hard uncontrolled beam
- verification: pending
- status: pending-pool

#### duvetyne (듀브틴)
- definition: Heavy black matte fabric. Material for blocking light and for negative fill
- spec: pending
- visualSignature: (tool, result is negative fill)
- promptFragment: duvetyne blackout fabric
- verification: pending
- status: pending-pool

#### reflector / bounce (리플렉터·바운스)
- definition: A white board or wall bounces the key back, replacing soft fill
- spec: pending
- visualSignature: Soft fill light
- promptFragment: bounce reflector soft fill
- verification: Probable (A) [C3]
- status: probable

#### feathering (페더링)
- definition: Uses the edge of the beam for uneven lighting
- spec: Easy with a flat front modifier
- visualSignature: Gentle brightness gradient
- promptFragment: feathered light edge, gradient falloff
- verification: pending
- status: pending-pool

## Natural light / time of day

#### direct sunlight (직사광)
- definition: 864,600 miles in diameter but a 0.5° point source in the sky. The hardest natural light
- visualSignature: Sharp shadows, strong contrast
- promptFragment: harsh direct sunlight, sharp hard shadows
- verification: Confirmed (A) [C11][C12]
- status: confirmed

#### overcast (흐린 날)
- definition: Clouds make the 180° hemisphere the light source. Nature's softbox
- visualSignature: Even diffused light with almost no shadows
- promptFragment: overcast soft diffused light, shadowless
- verification: Confirmed (A) [C11][C12]
- status: confirmed

#### golden hour / magic hour (골든아워·매직아워)
- canonicalId: cp.golden-hour
- relation: canonical
- definition: Low, red, soft light just after sunrise and just before sunset
- visualSignature: Long stretched shadows, warm golden light
- promptFragment: golden hour, warm low-angle sunlight, long shadows
- verification: Probable, reference (C) [C13]
- status: probable

#### blue hour (블루아워)
- canonicalId: cp.blue-hour
- relation: canonical
- definition: Sun below the horizon, afterglow dominated by blue, no sharp shadows at all
- visualSignature: Blue shadowless twilight
- promptFragment: blue hour, cool blue twilight, no harsh shadows
- verification: Probable, reference (C) [C14]
- status: probable

#### open shade (오픈 셰이드)
- definition: Shade without direct light, blue light reflected from the sky
- visualSignature: Soft, bluish shade
- promptFragment: open shade, soft cool-blue skylight
- verification: Probable, reference (C) [C12]
- status: probable

#### window light (윈도우 라이트)
- definition: Directional soft indoor natural light through a window
- visualSignature: Soft one-sided falloff, indoor mood
- promptFragment: soft directional window light indoors
- verification: pending
- status: pending-pool

#### dappled light (대플드 라이트)
- definition: Dappled natural light through leaves (same form as a cookie)
- visualSignature: Pattern of bright and dark patches
- promptFragment: dappled light through leaves
- verification: pending
- status: pending-pool
