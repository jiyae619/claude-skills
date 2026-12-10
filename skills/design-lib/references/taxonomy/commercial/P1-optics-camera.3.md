<!-- source: vibedesignlab.net/dictionary/commercial-photographic-taxonomy v1.0, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Commercial Photographic Taxonomy, Part 1: Optics / Camera

Lens types, depth of field, sensor/format, optical artifacts (flare, Bokeh, Chromatic Aberration, motion blur)

## D. anamorphic (anamorphic)

#### 2x-squeeze (2배 스퀴즈)
- definition: Standard Anamorphic that squeezes the long axis 2x and then desqueezes it
- spec: Squeeze 2.0x [C13]
- visualSignature: Wide aspect ratio, signature Anamorphic look
- promptFragment: 2x anamorphic squeeze, cinematic widescreen
- verification: Probable [C13]
- status: probable

#### 1.3x-squeeze (1.3배 스퀴즈)
- definition: Mild-compression alternative, preserves 95% of pixels
- spec: Squeeze 1.3x [C13]
- visualSignature: Subtle Anamorphic character, restrained look
- promptFragment: subtle 1.3x anamorphic character
- verification: Probable [C13]
- status: probable

#### oval-bokeh (타원 보케)
- definition: Out-of-focus highlights image as vertical ovals
- spec: Maintained even when stopped down with an 18-blade aperture (test) [C14]
- visualSignature: Vertically stretched oval background highlights
- promptFragment: oval anamorphic bokeh, vertically stretched highlights
- verification: Probable [C14]
- status: probable

#### horizontal-blue-flare (수평 청색 플레어)
- definition: Blue horizontal streak across the frame
- spec: Conventionally fixed horizontal (B), manufacturers say vertical is also possible (A) [C14]
- visualSignature: Blue rays extending horizontally from bright light sources
- promptFragment: horizontal blue anamorphic lens flare streak
- verification: Probable [C14]
- status: probable

#### vertical-streak (수직 스트릭)
- definition: Vertical flare variant specified by the manufacturer's primary source
- spec: RED 101 'horizontal or vertical' [C14]
- visualSignature: Vertical ray streaks
- promptFragment: vertical anamorphic flare streak
- verification: Probable [C14]
- status: probable

#### anamorphic-shallow-dof (아나모픽 얕은 심도)
- definition: Depth of field that becomes shallower by using a longer focal length at the same angle of view
- spec: Equivalent angle-of-view condition required (not unconditional) [C15]
- visualSignature: Cinematic shallow background separation
- promptFragment: anamorphic shallow cinematic depth (matched field of view)
- verification: Probable [C15]
- status: probable

#### desqueeze (디스퀴즈)
- definition: Restores the compressed image horizontally in post or projection
- spec: Required step [C13]
- visualSignature: Character emerges once the normal aspect ratio is restored
- promptFragment: desqueezed anamorphic frame
- verification: Probable [C13]
- status: probable

#### widescreen-2.39 (2.39 와이드스크린)
- definition: Ultra-wide aspect ratio that Anamorphic aims for
- spec: 2.39:1 / 2.40:1
- visualSignature: Cinema Scope frame, narrow at top and bottom
- promptFragment: 2.39:1 anamorphic widescreen aspect
- verification: pending
- status: pending-pool

## E. optical filters (optical filters)

#### nd-filter (ND 필터)
- definition: Reduces light only, without changing color
- spec: ND4=OD0.6=25% transmission=2 stops, 1 stop=OD0.3 [C21]
- visualSignature: Allows open aperture and Long Exposure in bright light
- promptFragment: neutral density filter, motion blur in daylight
- verification: Probable [C21]
- status: probable

#### nd-density-notation (ND 표기 체계)
- definition: Dual notation: Photography (Filter Factor) and cine (Optical Density)
- spec: ND4 = ND0.6, F-stops/Factor/OD/Transmission are mutually convertible [C21]
- visualSignature: (search/notation field)
- promptFragment: (not exposed in prompts)
- verification: Probable [C21]
- status: probable

#### pro-mist (프로미스트)
- definition: Softens detail, lowers contrast, local flare in highlights
- spec: Strengths 1/16, 1/8, 1/4, 1/2, 1~5 [C22]
- visualSignature: Soft Glow, prominent halation
- promptFragment: pro-mist diffusion, glowing highlights, soft halation
- verification: Probable [C22]
- status: probable

#### black-pro-mist (블랙 프로미스트)
- definition: Lowers contrast less and keeps blacks, gauze halation
- spec: Strengths such as 1/8 and 1/4, warmer at higher density [C22]
- visualSignature: Soft highlight Bloom with blacks preserved
- promptFragment: black pro-mist 1/4, gentle highlight bloom, blacks retained
- verification: Probable [C22]
- status: probable

#### diffusion-soft-focus (디퓨전·소프트포커스)
- definition: Soft-focus lens/filter that softens fine detail
- spec: Ray soft focus lens category [C1]
- visualSignature: Dreamy softening, highlight spread
- promptFragment: soft focus diffusion, dreamy glow
- verification: Probable [C1][C22]
- status: probable

#### polarizer (편광 필터)
- canonicalId: cp.polarizer
- relation: canonical
- definition: Suppresses reflections and glare, increases sky saturation
- spec: (no direct evidence)
- visualSignature: Reflection removal, deep sky, higher saturation
- promptFragment: polarizer, deep saturated sky, reduced glare
- verification: pending (gap)
- status: pending-gap

#### star-filter (스타 필터)
- definition: Diffracts point lights into radial starlight
- spec: (no direct evidence)
- visualSignature: Ray-like star points extending from highlights
- promptFragment: star filter, radiating light spikes
- verification: pending (gap)
- status: pending-gap

#### graduated-nd (그라데이션 ND)
- definition: Graduated filter that dims only part of the frame
- spec: (no direct evidence)
- visualSignature: Darkens only the sky, balances exposure
- promptFragment: graduated ND, balanced sky exposure
- verification: pending (gap)
- status: pending-gap
