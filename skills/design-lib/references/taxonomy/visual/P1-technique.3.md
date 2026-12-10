<!-- source: vibedesignlab.net/dictionary/visual-asset-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Visual Asset Taxonomy, Part 1: Technique

How it appears to be made

## 3D Render Style (3D Render)

A way of expressing 3D forms as if rendered in three dimensions. Divided into render looks such as clay, wireframe and Low-poly.

#### 3D Render (3D 렌더)
- role: Core
- description: General-purpose ray-tracing look. Typical 3D gloss/GI/shadows
- build: Three.js, 3D, Image(gen)
- goodWith: Glossy Finish, Matte Finish
- pending: yes

#### Clay Render (클레이 렌더)
- role: Core
- description: Soft, matte clay-like surfaces, rounded forms, friendly volume
- visual: Soft 3D · matte surface · friendly objects
- build: Three.js, 3D, Image(gen)
- goodWith: Matte Finish, Pastel, Soft Shading
- avoidWith: Blueprint Line, Cartographic Illustration, Cross-hatching, Engraved Line, Engraving, Etching
- promptFragment: soft clay render with matte surfaces and friendly rounded forms

#### Wireframe Render (와이어프레임 렌더)
- role: Core
- description: Expresses the faces and vertex structure of a 3D object with lines only
- visual: 3D skeleton · mesh structure · technical futurism
- build: Three.js, SVG, CSS
- goodWith: Monochrome, Monoline, Wireframe Line
- avoidWith: Film Grain, Watercolor
- promptFragment: wireframe render showing mesh edges, vertices, and spatial structure

#### Low-poly (로우폴리)
- role: Core
- description: Angular faces made of few polygons and simplified forms
- visual: Angular faces · simplified volume · retro/game sensibility
- build: Three.js, 3D, Image(gen)
- goodWith: Flat Fill, Limited Palette
- avoidWith: Engraved Line, Ink Bleed
- promptFragment: low-poly 3D form with simplified angular facets and flat shading

#### Isometric Render (아이소메트릭 렌더)
- role: Support
- description: 3D Isometric projection rendering. Used for games and Infographics
- build: Three.js, SVG
- goodWith: Flat Fill, Isometric, Limited Palette
- pending: yes

#### Voxel (복셀)
- role: Core
- description: 3D pixel art that builds forms from small cube blocks
- build: Three.js, Image(gen)
- goodWith: Grid-Based, Limited Palette
- avoidWith: Ink Bleed, Watercolor
- pending: yes

#### Toon Render (툰 렌더)
- role: Core
- description: 3D with comic-like simplified shading, strong outlines and unrealistic colors
- build: Three.js, Image(gen)
- goodWith: Cel Shading, Limited Palette, Outline Drawing
- avoidWith: Film Grain
- pending: yes

#### Ambient Occlusion Render (앰비언트 오클루전 렌더)
- role: Support
- description: Emphasizes shadows at contact points and corners to reveal structure and depth
- build: Three.js, 3D
- goodWith: Matte Finish, Monochrome
- pending: yes

#### Ray-traced Render (레이트레이스 렌더)
- role: Support
- description: Realistic rendering that physically calculates light reflection, refraction and shadows
- build: Three.js, 3D
- goodWith: Glass Material, Glossy Finish, Metallic Material
- pending: yes

#### Photoreal Render (포토리얼 렌더)
- role: Scaffold
- description: Materials, light and camera expression that look like a real photograph
- build: 3D, Image(gen)
- goodWith: Glossy Finish, Metallic Material
- pending: yes

#### Claymation (클레이메이션)
- role: Support
- description: Clay figure texture. Fingerprint marks, stop-motion feel
- build: Image(gen)
- goodWith: Matte Finish, Soft Light, Stylized
- avoidWith: Blueprint Line, Chrome Material
- pending: yes

#### Origami / Papercraft (오리가미/페이퍼크래프트)
- role: Support
- description: Folded paper geometry. Crease shadows, layer spacing
- build: Image(gen), Three.js
- goodWith: Layered/Overlap, Matte Finish, Pastel
- avoidWith: Chrome Material, Neon
- pending: yes

## 3D Material Finish

Material finishes in which 3D surfaces respond to light, such as glass, metal and ceramic.

#### Matte Finish (매트 마감)
- role: Support
- description: Calm material with soft surfaces and little light reflection
- build: Three.js, CSS, 3D
- goodWith: Clay Render, Soft Shading
- pending: yes

#### Glossy Finish (글로시 마감)
- role: Support
- description: Shiny surface reflections and a smooth material feel
- build: Three.js, CSS, 3D
- goodWith: Ray-traced Render, Soft Light
- avoidWith: Matte Paper, Paper Grain
- pending: yes

#### Glass Material (유리 재질)
- role: Core
- description: Glass material with transparency, Refraction, reflection and a sense of thickness
- visual: Transparency · Refraction · premium tech feel
- build: Three.js, WebGL, CSS
- goodWith: Blur, Glow, Refraction
- avoidWith: Cross-hatching, Etching, Ink Drawing, Letterpress, Paper Grain, Woodcut
- promptFragment: transparent glass material with subtle refraction, thickness, and clean reflections

#### Frosted Glass Material (프로스티드 글래스)
- role: Core
- description: Translucent, frosted glass surface, soft internal diffusion
- build: Three.js, CSS, WebGL
- goodWith: Blur, Glow, Soft Light
- avoidWith: Cross-hatching, Engraved Line
- pending: yes

#### Chrome Material (크롬 재질)
- role: Core
- description: Mirror-like metal reflection and a cool, futuristic surface feel
- visual: Mirror reflection · futuristic metal feel · cool luxury
- build: Three.js, WebGL
- goodWith: High Contrast, Ray-traced Render
- avoidWith: Botanical Illustration, Charcoal Drawing, Claymation, Cyanotype, Grainy Gradient, Ink Bleed, Ink Wash, Linocut, Origami / Papercraft, Paper Grain, Risograph, Ukiyo-e, Watercolor
- promptFragment: polished chrome material with mirror-like reflection and futuristic finish

#### Metallic Material (금속 재질)
- role: Core
- description: Material that expresses metal reflection, roughness and weight
- build: Three.js, WebGL, CSS
- goodWith: Hard Light, Ray-traced Render
- avoidWith: Paper Grain, Watercolor
- pending: yes

#### Ceramic Material (세라믹 재질)
- role: Core
- description: Hard surface that is smooth or softly glossy like porcelain
- build: Three.js, 3D
- goodWith: Matte Finish, Soft Light
- pending: yes

#### Plastic Material (플라스틱 재질)
- role: Support
- description: Light reflection like synthetic resin, soft color planes
- build: Three.js, CSS
- goodWith: Pastel, Soft Light
- pending: yes

#### Translucent Material (반투명 재질)
- role: Core
- description: Depth and translucency as if light passes through the interior
- build: Three.js, WebGL, CSS
- goodWith: Blur, Glow, Soft Light
- avoidWith: Cross-hatching, Engraved Line
- pending: yes

#### Holographic Material (홀로그래픽 재질)
- role: Core
- description: Futuristic surface with iridescent reflections and color shifts depending on angle
- build: Three.js, WebGL, CSS
- goodWith: Chromatic Aberration, Glow, Neon/Vivid
- avoidWith: Etching, Paper Grain, Woodcut
- pending: yes

#### Iridescent Material (이리데슨트 재질)
- role: Core
- description: Surface whose color varies with angle, like seashell or an oil film
- build: Three.js, WebGL
- goodWith: Glow, Pastel
- avoidWith: Engraved Line, Woodcut
- pending: yes
