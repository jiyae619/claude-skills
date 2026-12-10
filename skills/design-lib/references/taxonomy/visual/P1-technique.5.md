<!-- source: vibedesignlab.net/dictionary/visual-asset-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Visual Asset Taxonomy, Part 1: Technique

How it appears to be made

## Abstract & Generative

Abstract forms and generative patterns created with code. Gradients, particles and fields are typical.

#### Mesh Gradient (메시 그라디언트)
- role: Core
- description: Multiple color points mix organically into a soft flow of color planes
- visual: Soft color flow · modern background · abstract depth
- build: CSS, Canvas, WebGL, Image(gen)
- goodWith: Aurora Gradient, Glass Material, Glow, Grainy Gradient
- avoidWith: Blueprint Line, Etching, Woodcut
- promptFragment: soft mesh gradient with organic color blending and subtle atmospheric depth

#### Aurora Gradient (오로라 그라디언트)
- role: Core
- description: Abstract graphic in which hazy, glowing color bands overlap like an aurora
- build: CSS, Canvas, WebGL
- goodWith: Blur, Glow, Mesh Gradient
- avoidWith: Cross-hatching, Engraved Line
- pending: yes

#### Liquid Gradient (리퀴드 그라디언트)
- role: Core
- description: Liquid-like flowing color boundaries and fluid color changes
- build: CSS, Canvas, WebGL
- goodWith: Blob Shape, Glow
- avoidWith: Blueprint Line, Technical Line
- pending: yes

#### Grainy Gradient (그레이니 그라디언트)
- role: Core
- description: Adds noise or grain over a gradient to create texture and depth
- visual: Noise grain · soft color planes · digital texture
- build: CSS, SVG Filter, Canvas
- goodWith: Limited Palette, Mesh Gradient, Noise Texture
- avoidWith: Chrome Material, Glossy Surface
- promptFragment: grainy gradient with subtle noise texture over smooth color transitions

#### Blob Shape (블롭 형태)
- role: Core
- description: Round, irregular organic mass forms
- build: CSS, SVG, Canvas
- goodWith: Gradient Shading, Pastel, Soft Shading
- avoidWith: Blueprint Line, Technical Line
- pending: yes

#### Metaball (메타볼)
- role: Core
- description: Liquid-type abstract structure in which multiple organic masses appear to merge
- build: Canvas, WebGL, Three.js
- goodWith: Blob Shape, Glow
- avoidWith: Cross-hatching, Engraved Line
- pending: yes

#### Membrane Form (멤브레인 형태)
- role: Support
- description: Organic structure as if a thin membrane or surface were stretched and bent
- build: WebGL, Three.js
- goodWith: Glow, Translucent Material
- pending: yes

#### Particle Field (파티클 필드)
- role: Core
- description: Many particles distributed in space to express flow, energy and data
- visual: Particle distribution · data/energy feel · dynamic background
- build: Canvas, WebGL, Three.js
- goodWith: Glow, Neon/Vivid, Point Cloud
- avoidWith: Etching, Paper Grain
- promptFragment: subtle particle field suggesting data, energy, and distributed intelligence

#### Point Cloud (포인트 클라우드)
- role: Core
- description: Expresses form, space and data structure as a collection of dots
- build: Canvas, WebGL, Three.js
- goodWith: Monochrome, Particle Field
- pending: yes

#### Vector Field (벡터 필드)
- role: Core
- description: Expresses an invisible field through flows of lines or arrows with direction and force
- build: Canvas, SVG
- goodWith: Flow Field, Monoline
- pending: yes

#### Flow Field (플로우 필드)
- role: Core
- description: Generative graphic in which lines or particles move along an algorithmic flow
- visual: Fluid line flow · algorithmic sense · dynamic pattern
- build: Canvas, WebGL
- goodWith: Monoline, Procedural Lines, Vector Field
- promptFragment: algorithmic flow field with lines or particles following invisible vector forces

#### Waveform (웨이브폼)
- role: Core
- description: Expresses the flow of waves, sound, signals and energy with linear or abstract curves
- build: SVG, Canvas, CSS
- goodWith: Glow, Limited Palette, Monoline
- pending: yes

#### Orbital System (궤도 시스템)
- role: Core
- description: Expresses a system through a center and surrounding orbits and rotational relationships
- build: SVG, Canvas, CSS
- goodWith: Glow, Monoline, Radial
- pending: yes

#### Radial System (방사형 시스템)
- role: Core
- description: Circular or radial structure spreading outward from the center
- build: SVG, Canvas
- goodWith: Monoline, Radial
- pending: yes

#### Spiral System (나선형 시스템)
- role: Core
- description: Expresses growth, repetition, cycles and complexity in a spiral form
- build: SVG, Canvas
- goodWith: Limited Palette, Monoline
- pending: yes

#### Topographic Lines (지형 등고선)
- role: Core
- description: Expresses elevation, flow and surface structure through line spacing and form
- visual: Contour lines · terrain-like flow · data surface
- build: SVG, Canvas
- goodWith: Limited Palette, Monoline, Topographic Pattern
- promptFragment: topographic contour lines forming an abstract data landscape

#### Voronoi Cells (보로노이 셀)
- role: Core
- description: Cellular pattern divided by distance relationships between points
- build: Canvas, SVG, WebGL
- goodWith: Limited Palette, Monoline
- pending: yes

#### Crystalline Structure (결정 구조)
- role: Core
- description: Crystal-like angular faces, repeating grid, geometric growth pattern
- build: Three.js, SVG
- goodWith: Glass Material, Metallic Material
- pending: yes

#### Fractal Form (프랙탈 형태)
- role: Core
- description: Self-similar pattern in which small structures repeat to form a large structure
- build: Canvas, WebGL
- goodWith: Limited Palette, Monoline
- pending: yes

#### Parametric Surface (파라메트릭 표면)
- role: Core
- description: Curved surfaces, grids and fluid surfaces generated by mathematical parameters
- build: Three.js, WebGL
- goodWith: Glass Material, Glow, Metallic Material
- pending: yes

#### Procedural Lines (절차적 선)
- role: Support
- description: Repetitive or organic lines generated by algorithmic rules
- build: Canvas, SVG
- goodWith: Flow Field, Monoline
- pending: yes
