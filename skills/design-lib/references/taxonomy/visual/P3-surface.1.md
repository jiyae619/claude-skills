<!-- source: vibedesignlab.net/dictionary/visual-asset-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Visual Asset Taxonomy, Part 3: Surface

How line, shading, color, texture and effects are handled

## Linework & Stroke

Linework approach that sets the weight, texture and character of lines.

#### Monoline (모노라인)
- role: Core
- description: Uniform, orderly lines in which every line keeps the same weight
- visual: Uniform line weight · orderly structure · minimal impression
- build: SVG, CSS
- avoidWith: Collage Illustration
- promptFragment: clean monoline strokes with consistent stroke width and refined spacing

#### Hairline (헤어라인)
- role: Core
- description: Very thin, delicate lines for a precise, refined impression
- visual: Very thin lines · delicate luxury · precise structure
- build: SVG
- promptFragment: ultra-fine hairline strokes, refined precision, generous negative space

#### Outline Drawing (아웃라인 드로잉)
- role: Core
- description: Line-based expression that defines form mainly by an object's outline
- build: SVG
- pending: yes

#### Contour Line (컨투어 라인)
- role: Core
- description: Lines that suggest structure and volume by following an object's contour or form flow
- build: SVG
- pending: yes

#### Continuous Line (연속선 드로잉)
- role: Support
- description: Draws an object in one flow, almost without breaking the line
- build: SVG
- pending: yes

#### Clean Vector Line (클린 벡터 라인)
- role: Core
- description: Smooth, refined vector-based lines. Suited to digital graphics
- visual: Smooth curves · refined digital impression · scalable vector feel
- build: SVG
- avoidWith: Charcoal Drawing, Collage Illustration
- promptFragment: smooth clean vector linework with polished digital edges

#### Hand-drawn Line (핸드드로잉 라인)
- role: Support
- description: Uneven wobble and natural pen pressure as if drawn by hand
- build: SVG, Image(gen)
- avoidWith: Geometric Illustration
- pending: yes

#### Rough Ink Line (거친 잉크 라인)
- role: Support
- description: Textured lines showing ink bleed, breaks and rough edges
- build: SVG, Image(gen)
- pending: yes

#### Technical Line (테크니컬 라인)
- role: Core
- description: Precise, functional lines suited to drafting, design and measurement
- visual: Drafting lines · measuring lines · blueprint feel
- build: SVG
- avoidWith: Blob Shape, Liquid Gradient
- promptFragment: functional technical linework with precise guides and measurement logic

#### Blueprint Line (블루프린트 라인)
- role: Core
- description: Thin, precise auxiliary-line and dimension-line feel, like a blueprint or plan
- visual: Blueprint feel · auxiliary lines · technical coldness
- build: SVG, CSS
- avoidWith: Blob Shape, Children's Book Illustration, Clay Render, Claymation, Frutiger Aero, Ink Wash, Liquid Gradient, Mesh Gradient, Watercolor
- promptFragment: blueprint-like thin guide lines, dimension marks, and precise construction details

#### Engraved Line (인그레이빙 라인)
- role: Core
- description: Sharp, repetitive lines as if engraved on a plate, creating shading and ornamentation
- build: SVG
- avoidWith: Aurora Gradient, Clay Render, Cut-paper Illustration, Frosted Glass Material, Iridescent Material, Low-poly, Metaball, Translucent Material
- pending: yes

#### Wireframe Line (와이어프레임 라인)
- role: Core
- description: Expresses the skeleton of a 3D structure or the boundaries of faces with lines only
- build: SVG, Three.js
- pending: yes

#### Dashed Line (파선)
- role: Support
- description: Uses broken lines to express paths, hidden structure and auxiliary relationships
- build: SVG, CSS
- pending: yes

#### Dotted Line (도트 라인)
- role: Support
- description: Builds lines from a series of small dots to express connection or auxiliary information
- build: SVG, CSS
- pending: yes

## Tone & Shading

Tone treatment methods that create light and shade. Include Hatching, halftone and gradients.

#### Hatching (해칭)
- role: Core
- description: Shading technique that expresses light and shade and density by repeating parallel lines
- visual: Line-density shading · classical shading · fine depth
- promptFragment: subtle hatching lines to build tone and engraved depth

#### Cross-hatching (크로스해칭)
- role: Core
- description: Layers intersecting lines to create deep shading and texture
- visual: Deep shading · engraving-like density · classical texture
- avoidWith: Aurora Gradient, Clay Render, Cut-paper Illustration, Flat Design, Flat Vector Illustration, Frosted Glass Material, Glass Material, Iconography, Metaball, Sticker Art, Translucent Material
- promptFragment: dense cross-hatching with refined engraved tonal depth

#### Stippling (스티플링)
- role: Core
- description: Stipple-based shading that creates light and shade and texture through differences in the density of small dots
- pending: yes

#### Halftone Shading (하프톤 음영)
- role: Core
- description: Breaks tone down by dot size or spacing, like printing halftone dots
- visual: Halftone tone · print feel · retro pop
- promptFragment: halftone dot shading with print-inspired tonal breakdown

#### Screentone (스크린톤)
- role: Support
- description: Repeating dot, line and pattern tones used in comics and print
- pending: yes

#### Dithered Shading (디더링 음영)
- role: Core
- description: Creates midtones with limited colors or Pixel Pattern
- pending: yes

#### Ink Wash Shading (잉크 워시 음영)
- role: Support
- description: Soft light and shade using the tonal gradation, bleeding and layering of diluted ink
- pending: yes

#### Gradient Shading (그라디언트 음영)
- role: Support
- description: Expresses volume with a gradient in which color or lightness changes smoothly
- avoidWith: Cel Shading, Pixel Art, Screenprint
- pending: yes

#### Flat Fill (플랫 필)
- role: Core
- description: Concise expression that fills a form with a single color plane, without shading
- visual: Simple color planes · clear form · light UI-friendliness
- promptFragment: flat color fills with simple geometric clarity and no complex shading

#### Soft Shading (소프트 셰이딩)
- role: Support
- description: Creates volume with soft changes in light and shade and low edge definition
- avoidWith: Digital Brutalism
- pending: yes

#### Contour Shading (컨투어 음영)
- role: Support
- description: Expresses structure with lines or tones that follow the curves of a form
- pending: yes

#### Chiaroscuro (키아로스쿠로)
- role: Niche
- description: Classical shading that creates dramatic depth and volume with strong light-dark contrast
- pending: yes
