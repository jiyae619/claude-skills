<!-- source: vibedesignlab.net/dictionary/visual-asset-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Visual Asset Taxonomy, Part 3: Surface

How line, shading, color, texture and effects are handled

## Pattern & Ornament

Repeating patterns and ornamental elements. Give rhythm to backgrounds and borders.

#### Halftone Pattern (하프톤 패턴)
- role: Core
- description: Repeats dot size and spacing like printing halftone dots to create tone and ornamentation
- visual: Repeating halftone dots · print feel · retro texture
- build: SVG, CSS, SVG Filter
- promptFragment: halftone pattern with controlled dot scale and print-like texture

#### Dot Pattern (도트 패턴)
- role: Core
- description: Arranges dots repeatedly to create rhythm, texture and background ornament
- build: SVG, CSS, SVG Filter
- pending: yes

#### Line Pattern (라인 패턴)
- role: Core
- description: Repeats lines to create directionality, density and surface texture
- build: SVG, CSS, SVG Filter
- pending: yes

#### Checker Pattern (체커 패턴)
- role: Support
- description: Creates contrast and rhythm with a grid-type square pattern
- build: SVG, CSS, SVG Filter
- pending: yes

#### Grid Pattern (그리드 패턴)
- role: Core
- description: Grid pattern used for graphic backgrounds or surface ornament
- build: SVG, CSS, SVG Filter
- pending: yes

#### Blueprint Grid Pattern (블루프린트 그리드 패턴)
- role: Core
- description: Technical pattern with a precise grid and auxiliary lines, like a blueprint background
- visual: Blueprint background · precise grid · auxiliary lines
- build: SVG, CSS, SVG Filter
- promptFragment: subtle blueprint grid pattern with fine construction guides

#### Wave Pattern (웨이브 패턴)
- role: Core
- description: Expresses flow and fluidity with repeating wave-form lines or planes
- build: SVG, CSS, SVG Filter
- pending: yes

#### Topographic Pattern (지형도 패턴)
- role: Core
- description: Repeating contour lines that suggest the flow of terrain, data and surfaces
- build: SVG, CSS, SVG Filter
- pending: yes

#### Hatch Pattern (해치 패턴)
- role: Core
- description: Repeats parallel or crossing lines to create density and a sense of shading
- build: SVG, CSS, SVG Filter
- pending: yes

#### Circuit Pattern (회로 패턴)
- role: Core
- description: Technical ornamental pattern in which lines and nodes repeat like a circuit board
- build: SVG, CSS, SVG Filter
- pending: yes

#### Pixel Pattern (픽셀 패턴)
- role: Core
- description: Repeating small square pixel units create digital texture or retro sensibility
- build: SVG, CSS, SVG Filter
- avoidWith: Anatomical Illustration
- pending: yes

#### Guilloche Pattern (기요셰 패턴)
- role: Core
- description: Ornamental pattern of repeating intricate curves, like banknotes or security printing
- build: SVG, CSS, SVG Filter
- pending: yes

#### Moiré Pattern (무아레 패턴)
- role: Core
- description: Interference pattern created when two patterns overlap, producing optical tension
- build: SVG, CSS, SVG Filter
- pending: yes

#### Ornamental Border (장식 테두리)
- role: Niche
- description: Repeating frame graphic that decorates the edges of an image or area
- build: SVG, CSS, SVG Filter
- pending: yes

#### Corner Ornament (코너 장식)
- role: Niche
- description: Ornamental graphic element placed at the corners of a frame or box
- build: SVG, CSS, SVG Filter
- pending: yes

#### Divider Ornament (디바이더 장식)
- role: Niche
- description: Ornamental divider graphic that separates content or areas
- build: SVG, CSS, SVG Filter
- pending: yes

## Optical Effect

Post-processing effects that imitate light and lenses, such as Glow, Glitch and Refraction.

#### Glow (글로우)
- role: Core
- description: Light-emitting effect as if light spreads to its surroundings
- visual: Glow · futuristic feel · draws focus
- build: CSS, SVG Filter, Canvas
- avoidWith: Engraving, Ink Drawing, Letterpress, Linocut
- promptFragment: subtle controlled glow used as a precise highlight, not excessive decoration

#### Bloom (블룸)
- role: Support
- description: Strong light bleeds across the screen and bright areas diffuse softly
- build: CSS, Canvas, WebGL
- pending: yes

#### Blur (블러)
- role: Support
- description: Blurs forms to create depth, speed and an out-of-focus effect
- visual: Soft depth · out of focus · layer separation
- build: CSS, SVG Filter
- avoidWith: Engraving, Pixel Art, Screenprint, Woodcut
- promptFragment: soft blur for atmospheric separation and subtle depth

#### Lens Flare (렌즈 플레어)
- role: Niche
- description: Light flare that occurs when strong light enters a camera lens
- build: Canvas, Image(gen)
- pending: yes

#### Chromatic Aberration (색수차)
- role: Core
- description: RGB colors shift slightly out of register, creating lens distortion or a digital feel
- build: CSS, SVG Filter, Canvas
- pending: yes

#### RGB Split (RGB 분리)
- role: Core
- description: Separates the red, green and blue channels for Glitch or electronic distortion
- build: CSS, Canvas
- pending: yes

#### Scanline (스캔라인)
- role: Core
- description: Screen texture of repeating horizontal lines, like a CRT or old display
- build: CSS, SVG Filter
- pending: yes

#### Glitch (글리치)
- role: Core
- description: Intentionally expresses digital errors, breakage, distortion and noise
- visual: Digital error · breakage · tension
- build: CSS, Canvas, SVG Filter
- avoidWith: Anatomical Illustration, Botanical Illustration, Cartographic Illustration, Children's Book Illustration, Etching, Gouache, Lithograph, Scientific Illustration, Ukiyo-e, Watercolor
- promptFragment: controlled glitch distortion with digital artifacts, used sparingly

#### Liquid Distortion (리퀴드 왜곡)
- role: Core
- description: Effect in which the image bends and flows as if passing through a liquid surface
- build: WebGL, Canvas, SVG Filter
- pending: yes

#### Noise Displacement (노이즈 디스플레이스먼트)
- role: Core
- description: Distortion that warps an image or lines using random noise values
- build: WebGL, Canvas, SVG Filter
- pending: yes

#### Refraction (굴절)
- role: Core
- description: Effect in which light passes through glass or liquid so the image behind appears bent
- visual: Bending of light · premium depth · glass/liquid sensation
- build: WebGL, Three.js
- avoidWith: Risograph
- promptFragment: subtle refraction through glass or liquid, creating premium optical depth

#### Caustics (카스틱스)
- role: Niche
- description: Optical effect in which light passing through a water or glass surface forms bright curved patterns
- build: WebGL, Three.js
- pending: yes

## Subject Treatment

Degree of abstraction that decides how Realistic or abstract the subject is treated.

#### Realistic (사실적)
- role: Core
- description: True to reality. Detail, texture and proportion all as in the real object
- pending: yes

#### Stylized (양식화)
- role: Core
- description: Reality-based exaggeration/simplification. Character illustration, mascots
- pending: yes

#### Simplified (단순화)
- role: Core
- description: Leaves only the core form. Icons, Infographic elements
- pending: yes

#### Geometric/Abstract (기하/추상)
- role: Core
- description: Reduced to geometric forms. Combination of circles, triangles and squares
- pending: yes

#### Silhouette (실루엣)
- role: Core
- description: Single-color form with only the outline left. Maximum simplification
- pending: yes

#### Outline/Stroke-only (외곽선만)
- role: Support
- description: Form with outline only. Interior left empty
- pending: yes

#### Detailed (정교한/장식적)
- role: Support
- description: Rich decorative detail. Patterns, motifs
- pending: yes

#### Chibi (치비/SD)
- role: Support
- description: Exaggerated proportions (head:body 1:1 to 2). Extreme cuteness
- pending: yes
