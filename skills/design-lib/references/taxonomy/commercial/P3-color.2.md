<!-- source: vibedesignlab.net/dictionary/commercial-photographic-taxonomy v1.0, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Commercial Photographic Taxonomy, Part 3: Color

color temperature (Kelvin, CTB/CTO gel system), color management (ASC CDL·ACES), Grading Looks, color reproduction of film stocks

## Slot C: Grading Looks lineage

#### teal and orange (틸 앤드 오렌지)
- definition: Complementary grade that pushes highlights/skin to orange and shadows to teal
- spec: (no quantitative evidence, MJ token absent) [C20]
- visualSignature: Color separation of warm skin against a cool background
- promptFragment: teal and orange color grade, complementary split
- verification: Probable, weak evidence [C20]
- status: probable

#### bleach bypass (블리치 바이패스)
- definition: Technique that weakens or skips bleaching so that silver crystals remain along with the color dyes (synonyms: skip bleach, silver retention)
- spec: Saturation↓, latitude↓, contrast↑, grain↑ [C15]
- visualSignature: Muted color + deep blacks, effect of black-and-white overlaid on color
- promptFragment: bleach bypass, desaturated high contrast, silver retention
- verification: Confirmed [C15][C16]
- status: confirmed

#### silver retention (ENR/ACE/CCE) (실버 리텐션)
- definition: Family of print processes that controls four factors (contrast, saturation, grain, black density) by the amount of retained silver
- spec: 'ENR 60%'=1000nm IR density 0.60. full bypass=IR 240 (about 4x silver), CCE=IR 180~190 (about 75%), ACE adjusted 30/40/60% [C16]
- visualSignature: Desaturation and deepened blacks by strength (desaturated faces in Saving Private Ryan)
- promptFragment: silver retention process, deep crushed blacks
- verification: Probable [C16]
- status: probable

#### cross-process (크로스 프로세스)
- definition: Technique of processing film in a non-standard developer to get color shifts and contrast distortion
- spec: (no quantitative evidence, MJ token absent) [C20]
- visualSignature: Cyan/yellow shift, High Contrast, fluorescent highlights
- promptFragment: cross-processed film, shifted colors, high contrast
- verification: Probable, model-specific reference [C20]
- status: probable

#### day-for-night (데이 포 나이트)
- definition: Technique that renders daytime shooting as night (alias la nuit américaine)
- spec: About 2 f-stops under (aperture kept with ND), 3200K tungsten film turns unlit areas moonlight blue. The basis of the blue cast is the Purkinje effect [C17]
- visualSignature: Dark blue tone, only artificial light is white, moonlight blue
- promptFragment: day for night, moonlight blue underexposed
- verification: Probable [C17]
- status: probable

#### film noir tone (필름 누아르 톤)
- definition: Low-key black-and-white visual style
- spec: German Expressionist cinematography lineage, John Alton 'light-in-darkness', term from Nino Frank 1946 [C18]
- visualSignature: Dramatic hard shadows, High Contrast black-and-white, Silhouette
- promptFragment: film noir lighting, low-key high-contrast black and white
- verification: Confirmed [C18], MJ token [C20]
- status: confirmed

#### desaturated / muted (탈채도·뮤트)
- definition: Grade that lowers saturation for a restrained palette
- spec: Part of the bleach bypass signature [C15]
- visualSignature: Dull, grayish color, low saturation
- promptFragment: desaturated muted color palette, low saturation
- verification: Probable [C15]
- status: probable

#### high saturation commercial (고채도 커머셜)
- definition: Vivid look with raised saturation for products and advertising
- spec: Velvia RMS 9 high saturation, Velvia 100 ultra-high-saturation equivalent [C12]
- visualSignature: Intense primary colors, impactful product color
- promptFragment: high saturation commercial, punchy vivid colors
- verification: Probable [C12]
- status: probable

#### color grading (컬러 그레이딩)
- definition: Umbrella term for adjusting the color and tone of the whole image in post
- spec: Listed as an MJ style token [C20]
- visualSignature: Unified color mood
- promptFragment: cinematic color grading
- verification: Probable, model-specific reference [C20]
- status: probable

#### split toning (스플릿 토닝)
- canonicalId: cp.split-toning
- relation: canonical
- definition: Technique of tinting highlights and shadows with different hues
- spec: Listed as an MJ style token [C20]
- visualSignature: Separation such as warm highlights/cool shadows
- promptFragment: split toning, warm highlights cool shadows
- verification: Probable, model-specific reference [C20]
- status: probable

#### cinematic haze (시네마틱 헤이즈)
- canonicalId: cp.cinematic-haze
- relation: canonical
- definition: Look in which saturation and contrast are softly lowered by atmosphere and flare
- spec: Listed as an MJ style token [C20]
- visualSignature: Hazy fog feel, low contrast, light bleed
- promptFragment: cinematic haze, atmospheric glow
- verification: Probable, model-specific reference [C20]
- status: probable

#### ASC CDL / ACES / LUT (색관리 용어(CDL/ACES/LUT))
- definition: Industry-standard data format for post color correction and color space management
- spec: **Absent** from the MJ token catalog, only Gamma/White Balance tokens exist [C20]
- visualSignature: (visual effect in prompts unclear)
- promptFragment: applied LUT color grade (effectiveness unverified)
- verification: Probable, per-model effectiveness needs checking [C20]
- status: probable
