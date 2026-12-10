<!-- source: vibedesignlab.net/dictionary/commercial-photographic-taxonomy v1.0, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Commercial Photographic Taxonomy, Part 1: Optics / Camera

Lens types, depth of field, sensor/format, optical artifacts (flare, Bokeh, Chromatic Aberration, motion blur)

## B. aperture / DoF (aperture / DoF)

#### shallow-dof (얕은 심도)
- definition: A large aperture and long focal length blur everything outside the focal plane
- spec: CoC d=[f²/(N(S₁−f))]· | S₂−S₁ | /S₂ [C24]
- visualSignature: Subject separation, background melts away
- promptFragment: shallow depth of field, subject isolation, soft background
- verification: Confirmed [C24][C10]
- status: confirmed

#### deep-focus (깊은 심도)
- definition: A short focal length and a stopped-down aperture give sharpness throughout
- spec: 18mm is deeper than 105mm, f/16 > f/4 [C10]
- visualSignature: Sharp from foreground to infinity
- promptFragment: deep focus, everything sharp front to back
- verification: Confirmed [C10], Probable [C11]
- status: confirmed

#### hyperfocal (과초점거리)
- definition: Focusing at H gives maximum depth from H/2 to infinity
- spec: H=L²/(f×d); FF 50mm f/8≈12m, 35mm f/8≈6.1m, 17mm f/8≈1.4m [C8][C10]
- visualSignature: Landscape look with near and far both sharp
- promptFragment: hyperfocal deep landscape, sharp near to infinity
- verification: Confirmed [C8][C10][C11]
- status: confirmed

#### bokeh (보케)
- definition: Blur in which out-of-focus point lights spread into circle-of-confusion discs
- spec: CoC disc diameter is proportional to the distance difference from the focal plane [C24]
- visualSignature: Background highlights become soft discs
- promptFragment: creamy bokeh, soft rounded highlight discs
- verification: Probable [C24]
- status: probable

#### fast-lens-speed (렌즈 스피드)
- definition: Light-gathering ability of a lens with a large maximum aperture
- spec: Ray 'speed of a lens' chapter [C3]
- visualSignature: Bright open aperture, low-light shooting, Shallow Depth of Field
- promptFragment: fast lens wide open, low-light rendering
- verification: Confirmed [C3][C5]
- status: confirmed

#### diffraction-softening (회절 연화)
- definition: Stopping down too far lowers contrast through diffraction
- spec: Degradation at all levels from around f/11, f/8 for high-resolution sensors [C12]
- visualSignature: Overall softness at small apertures, f/16 is inferior to f/1.4
- promptFragment: diffraction softening at small aperture
- verification: Probable [C12]
- status: probable

#### focus-fall-off (초점 이탈감)
- definition: How blur spreads from the focal plane into the background
- spec: Standard lens characteristic vocabulary [C18]
- visualSignature: Soft or abrupt focus transition
- promptFragment: gradual focus fall-off, smooth transition to blur
- verification: Probable [C18]
- status: probable

#### focus-breathing (포커스 브리딩)
- definition: Angle of view changes slightly on focus-shift
- spec: Varies by focal length (medium at 35mm, very low at 75/100mm) [C19]
- visualSignature: The frame zooms in and out slightly during focus adjustment
- promptFragment: minimal focus breathing
- verification: Probable [C18][C19]
- status: probable

#### focus-shift (초점 이동)
- definition: At open aperture, spherical aberration shifts the actual focal plane
- spec: Accompanies lenses with low micro-contrast [C12]
- visualSignature: Precise focus drifts at open aperture, soft Glow
- promptFragment: wide-open spherical glow, focus shift
- verification: Probable [C12]
- status: probable

#### t-stop-vs-f-stop (T스톱/F스톱)
- definition: F is the geometric aperture ratio, T is the measured transmission-corrected value
- spec: Cine lens T-stop notation practice [C16][C19]
- visualSignature: Exposure consistency (cine), depth-of-field calculation (Photography)
- promptFragment: rated T-stop cinema exposure
- verification: Probable [C16]
- status: probable

#### rack-focus (랙 포커스)
- canonicalId: cp.rack-focus
- relation: canonical
- definition: Move focus from one subject to another (for stills, corresponds to selective focus)
- spec: (no direct evidence, Mercado mentions the focus axis)
- visualSignature: Guides the eye with selective focus
- promptFragment: selective focus pull, rack focus emphasis
- verification: pending (gap)
- status: pending-gap

## C. sensor / format (sensor / format)

#### full-frame-look (풀프레임 룩)
- definition: 36x24mm reference sensor, crop-factor 1
- spec: CoC 0.025mm (≈0.03), equivalence baseline [C9][C23]
- visualSignature: Baseline for standard depth and angle of view
- promptFragment: full-frame rendering, 35mm format look
- verification: Confirmed [C7][C9][C23]
- status: confirmed

#### aps-c-crop (APS-C 크롭)
- definition: 23.6x15.7mm, crop-factor 1.5
- spec: CoC 0.020mm, 55mm → diagonal 28.7° [C7][C9]
- visualSignature: Narrower angle of view, tends toward Deep DoF
- promptFragment: APS-C crop sensor field of view
- verification: Confirmed [C7][C9]
- status: confirmed

#### super35-look (슈퍼35 룩)
- definition: Nominal 18x24mm cine format
- spec: About 1.5x angle-of-view conversion versus FF (nominal) [R1 partial]
- visualSignature: Standard cine angle of view, equivalent aperture about T×1.4~1.5
- promptFragment: Super 35 cinema format framing
- verification: Probable [C23], but the quantification of the depth difference is rebutted by R1
- status: probable

#### medium-format-look (미디엄 포맷 룩)
- definition: Large sensor in the 6x6cm class
- spec: CoC 0.045mm [C9]
- visualSignature: Extremely Shallow Depth of Field, soft tonal transitions
- promptFragment: medium format look, ultra-smooth gradation, shallow rendering
- verification: Probable [C9]
- status: probable

#### large-format-look (대형 포맷 룩)
- definition: 4x5 inch sheet-film class
- spec: CoC 0.1mm [C9]
- visualSignature: Extreme depth control, combined with PC movements
- promptFragment: large format 4x5 rendering, view camera look
- verification: Probable [C9]
- status: probable

#### crop-factor (크롭 팩터)
- definition: Per-format angle of view and equivalence conversion factor
- spec: FF=1, APS-C=1.5, CX 1-inch=2.8 [C7]
- visualSignature: The same lens images with a narrower angle of view
- promptFragment: crop factor equivalent field of view
- verification: Confirmed [C7], equivalence normalization [C23]
- status: confirmed

#### coc-per-format (포맷별 착란원)
- definition: Standard per-format value for the permissible blur disc
- spec: FF 0.025, DX 0.020, 6x6 0.045, 4x5 0.1mm [C9]
- visualSignature: The larger the format, the shallower the perceived depth of field
- promptFragment: (evidence/calculation field, recommended not to expose in prompts)
- verification: Probable [C9]
- status: probable
