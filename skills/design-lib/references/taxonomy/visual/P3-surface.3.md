<!-- source: vibedesignlab.net/dictionary/visual-asset-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Visual Asset Taxonomy, Part 3: Surface

How line, shading, color, texture and effects are handled

## Texture & Surface

Texture overlays applied to a surface, such as paper grain, Film Grain and noise.

#### Paper Grain (종이 그레인)
- role: Core
- description: Natural paper texture in which paper fibers and fine surface grain are visible
- visual: Paper fibers · analog sensibility · warm surface
- build: SVG Filter, CSS, Image(gen)
- avoidWith: Chrome Material, Cyberpunk, Glass Material, Glossy Finish, Holographic Material, Metallic Material, Particle Field, Synthwave, Vaporwave, Y2K Futurism
- promptFragment: subtle paper grain texture with tactile editorial warmth

#### Archival Paper Texture (아카이브 종이 질감)
- role: Core
- description: Classical paper surface feel, like old documents or museum materials
- build: Image(gen)
- pending: yes

#### Blueprint Paper Texture (블루프린트 종이 질감)
- role: Core
- description: Technical, cool surface texture like blueprint paper
- build: CSS, Image(gen)
- pending: yes

#### Newsprint Texture (신문지 질감)
- role: Support
- description: Newsprint texture of thin paper, Ink Bleed and low print quality
- build: Image(gen)
- pending: yes

#### Risograph Grain (리소그래프 그레인)
- role: Core
- description: Riso print's characteristic coarse grain, color bleed and misregistered print texture
- build: Image(gen), SVG Filter
- pending: yes

#### Screenprint Texture (실크스크린 질감)
- role: Core
- description: Edges as if color planes were printed in layers, ink thickness, handmade print feel
- build: Image(gen)
- pending: yes

#### Halftone Texture (하프톤 질감)
- role: Core
- description: Dot-based texture in which printing halftone dots show across the whole surface
- build: SVG Filter, CSS
- pending: yes

#### Noise Texture (노이즈 텍스처)
- role: Core
- description: Texture that adds random grain or pixels to reduce the flatness of a digital surface
- build: SVG Filter, CSS, Canvas
- pending: yes

#### Film Grain (필름 그레인)
- role: Core
- description: Fine grain and uneven surface feel like analog film
- build: CSS, SVG Filter, Image(gen)
- avoidWith: Cel Shading, Flat Design, Flat Vector Illustration, Iconography, Infographic, Isometric Illustration, Sticker Art, Toon Render, Vector Illustration, Wireframe Render
- pending: yes

#### Digital Noise (디지털 노이즈)
- role: Support
- description: Digital random pixel noise. Uniform and cold
- build: CSS, SVG Filter
- pending: yes

#### Grain Gradient (그레인 그라디언트)
- role: Core
- description: Fine grain on a gradient. Adds depth to flat
- build: CSS, SVG Filter
- pending: yes

#### Distressed/Grunge (디스트레스드/그런지)
- role: Support
- description: Scratches, stains, wear marks. Rough and raw
- build: Image(gen)
- pending: yes

#### Ink Bleed (잉크 번짐)
- role: Core
- description: Expression as if ink soaks into paper and the edges spread
- build: Image(gen), SVG Filter
- avoidWith: Chrome Material, Flat Vector Illustration, Geometric Illustration, Infographic, Isometric Illustration, Low-poly, Technical Illustration, Vector Illustration, Voxel
- pending: yes

#### Ink Smudge (잉크 얼룩)
- role: Support
- description: Smudge as if ink were rubbed by hand or a tool
- build: Image(gen)
- pending: yes

#### Embossed Surface (엠보싱 표면)
- role: Support
- description: Three-dimensional pressure texture as if the surface protrudes upward
- build: CSS, SVG Filter
- avoidWith: Flat Design
- pending: yes

#### Debossed Surface (디보싱 표면)
- role: Support
- description: Recessed texture as if the surface were pressed inward
- build: CSS, SVG Filter
- pending: yes

#### Matte Paper (매트 종이)
- role: Core
- description: Matte paper surface with little light reflection and a soft touch
- build: CSS
- avoidWith: Glossy Finish
- pending: yes

#### Glossy Surface (글로시 표면)
- role: Support
- description: Smooth, glossy surface that strongly reflects light
- build: CSS
- avoidWith: Gouache, Grainy Gradient, Pencil Sketch, Risograph, Woodcut
- pending: yes

#### Misregistration (미스레지스트레이션)
- role: Support
- description: Color plate misregistration. Riso/screen-print imperfect registration
- build: Image(gen), CSS
- pending: yes

#### Brushed Metal (브러시드 메탈)
- role: Support
- description: Fine linear texture as if a metal surface were rubbed in one direction
- build: CSS, Image(gen)
- pending: yes

#### Acrylic Surface (아크릴 표면)
- role: Support
- description: Smooth, light surface of the transparent or translucent plastic family
- build: CSS
- pending: yes

#### Marble Texture (대리석 질감)
- role: Support
- description: Irregular grain of natural stone, luxurious color flow, hard surface feel
- build: Image(gen), CSS
- pending: yes

#### Concrete Texture (콘크리트 질감)
- role: Support
- description: Rough, fine grain, achromatic industrial surface feel
- build: Image(gen), CSS
- pending: yes

#### Fabric Texture (패브릭 질감)
- role: Support
- description: Fabric weave, fibers, soft surface
- build: Image(gen)
- pending: yes

#### Holographic Foil (홀로그래픽 포일)
- role: Core
- description: Surface effect like thin metal foil whose iridescence changes with angle
- build: CSS, WebGL
- pending: yes

#### Pearlescent Surface (진주광 표면)
- role: Core
- description: Surface showing soft, multilayered color reflections like a pearl
- build: CSS, WebGL
- pending: yes
