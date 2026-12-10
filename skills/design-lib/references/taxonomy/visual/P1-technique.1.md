<!-- source: vibedesignlab.net/dictionary/visual-asset-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Visual Asset Taxonomy, Part 1: Technique

How it appears to be made

## Printmaking & Drawing

Analog production techniques that look printed or drawn by hand. The physical qualities of ink and paper show through.

#### Etching (에칭)
- role: Core
- description: Etched metal-plate print look. Fine lines and classical shading
- build: SVG, Image(gen), Hybrid
- goodWith: Archival Paper Texture, Cross-hatching, Engraved Line, Monochrome, Ornamental Border
- avoidWith: Clay Render, Glass Material, Glitch, Holographic Material, Mesh Gradient, Neon, Particle Field, Vaporwave, Y2K Futurism
- pending: yes

#### Engraving (인그레이빙)
- role: Core
- description: Burin engraved lines. Precise parallel-line shading, classical book illustration feel
- build: SVG, Image(gen)
- goodWith: Archival Paper Texture, Cross-hatching, Hairline, Monochrome
- avoidWith: Blur, Clay Render, Glow
- pending: yes

#### Woodcut (목판화풍)
- role: Core
- description: Rough, strong planes, thick lines, high-contrast handcrafted print
- build: SVG, Image(gen)
- goodWith: High Contrast, Limited Palette, Paper Grain
- avoidWith: Blur, Glass Material, Glossy Surface, Holographic Material, Iridescent Material, Mesh Gradient
- pending: yes

#### Linocut (리노컷)
- role: Niche
- description: Simplified forms, bold plane divisions, rough handcrafted edges
- build: SVG, Image(gen)
- goodWith: Flat Fill, Limited Palette, Paper Grain
- avoidWith: Chrome Material, Glow
- pending: yes

#### Lithograph (석판화풍)
- role: Support
- description: Soft tones, hand-drawn texture, painterly surface feel
- build: Image(gen)
- goodWith: Muted, Paper Grain, Soft Shading
- avoidWith: Glitch, Neon
- pending: yes

#### Screenprint (실크스크린풍)
- role: Core
- description: Crisp color planes, limited palette, poster-like print feel
- build: Image(gen), SVG
- goodWith: Flat Fill, Halftone Pattern, Limited Palette, Screenprint Texture
- avoidWith: Blur, Gradient Shading
- pending: yes

#### Risograph (리소그래프풍)
- role: Core
- description: Limited spot colors, print misregistration, coarse grain, indie publication sensibility
- build: Image(gen)
- goodWith: Flat Fill, Limited Palette, Misregistration, Risograph Grain
- avoidWith: Chrome Material, Glossy Surface, Refraction
- pending: yes

#### Ink Drawing (잉크 드로잉)
- role: Core
- description: Crisp pen or brush ink lines and strong contrast
- build: SVG, Image(gen)
- goodWith: Cross-hatching, Ink Bleed, Monochrome, Paper Grain
- avoidWith: Glass Material, Glow
- pending: yes

#### Ink Wash (수묵/잉크 워시)
- role: Core
- description: Bleeding, tonal gradation and faint shading of water-diluted ink. East Asian ink painting sensibility
- build: Image(gen)
- goodWith: Ink Wash Shading, Monochrome, Negative Space, Paper Grain
- avoidWith: Blueprint Line, Chrome Material, Neon
- pending: yes

#### Pencil Sketch (연필 스케치)
- role: Support
- description: Pencil lines, underdrawing, drawing that shows pen pressure
- build: Image(gen)
- goodWith: Contour Shading, Hand-drawn Line, Monochrome, Paper Grain
- avoidWith: Glossy Surface, Neon
- pending: yes

#### Charcoal Drawing (목탄 드로잉)
- role: Niche
- description: Soft, dark light and shade, rough smudging, strong texture
- build: Image(gen)
- goodWith: High Contrast, Monochrome, Paper Grain
- avoidWith: Chrome Material, Clean Vector Line
- pending: yes

#### Watercolor (수채화풍)
- role: Support
- description: Paint transparency, bleeding, water marks, soft color layering
- build: Image(gen)
- goodWith: Ink Bleed, Paper Grain, Pastel, Soft Shading
- avoidWith: Blueprint, Blueprint Line, Chrome Material, Glitch, Metallic Material, Pixel Art, Synthwave, Technical Illustration, Voxel, Wireframe Render
- pending: yes

#### Gouache (과슈풍)
- role: Support
- description: Opaque, matte color planes, soft brush marks
- build: Image(gen)
- goodWith: Flat Fill, Matte Paper, Pastel
- avoidWith: Glitch, Glossy Surface, Neon
- pending: yes

#### Collage Illustration (콜라주 일러스트)
- role: Core
- description: Heterogeneous layered combination of paper, photos, textures and shapes as if cut and pasted
- build: Image(gen), Hybrid
- goodWith: Asymmetric, Layered/Overlap, Paper Grain
- avoidWith: Clean Vector Line, Monoline
- pending: yes

#### Cut-paper Illustration (컷페이퍼 일러스트)
- role: Core
- description: Simple shapes, layers and shadows as if cut from paper and stacked
- build: SVG, Image(gen)
- goodWith: Flat Fill, Layered/Overlap, Pastel
- avoidWith: Cross-hatching, Engraved Line
- pending: yes

#### Flat Vector Illustration (플랫 벡터 일러스트)
- role: Core
- description: Vector-based illustration with simple shapes, flat colors and clear outlines
- build: SVG
- goodWith: Clean Vector Line, Flat Fill, Limited Palette, Monoline
- avoidWith: Cross-hatching, Film Grain, Ink Bleed
- pending: yes

#### Cyanotype (시아노타입)
- role: Niche
- description: Prussian blue silhouette. Photosensitive paper + UV exposure
- build: Image(gen)
- goodWith: Monochrome, Paper Grain, Silhouette
- avoidWith: Chrome Material, Neon
- pending: yes

#### Ukiyo-e (우키요에)
- role: Support
- description: Japanese woodblock multicolor printing. Flat color planes, bold outlines, bokashi technique
- build: Image(gen)
- goodWith: Flat Fill, Limited Palette, Outline Drawing
- avoidWith: Chrome Material, Glitch
- pending: yes

#### Letterpress (레터프레스)
- role: Niche
- description: Letterpress/plate impression. Deboss marks, varying ink density
- build: Image(gen)
- goodWith: Debossed Surface, Limited Palette, Paper Grain
- avoidWith: Glass Material, Glow
- pending: yes

## Specialized Illustration

Specialized explanatory illustration that accurately describes an object's structure and working principle. Aims for the clarity of technical and scientific documents.

#### Technical Illustration (테크니컬 일러스트)
- role: Scaffold
- description: Precise explanatory illustration that clearly describes an object's structure, parts and working principle
- visual: Precise lines · callouts/Labels · structural explanation · clarity like technical documents
- build: SVG, Hybrid
- goodWith: Annotation Diagram, Blueprint Line, Isometric, Monoline, Technical Line
- avoidWith: Ink Bleed, Watercolor
- promptFragment: precise technical illustration with clean structural lines, callouts, and diagrammatic clarity

#### Scientific Illustration (과학 일러스트)
- role: Scaffold
- description: Representational style that depicts organisms, materials and natural phenomena accurately and analytically
- visual: Analytical depiction · accurate structure · observation-record feel
- build: Image(gen), SVG
- goodWith: Annotation Diagram, Cross-section View, Hairline, Limited Palette
- avoidWith: Glitch, Neon
- promptFragment: analytical scientific illustration with accurate structure and restrained detail

#### Botanical Illustration (식물 세밀화)
- role: Scaffold
- description: Accurate, detailed rendering of plant leaves, stems, flowers and roots
- visual: Plant specimen feel · delicate lines · naturalistic precision
- build: Image(gen), SVG
- goodWith: Detailed, Earth Tone, Hairline, Paper Grain
- avoidWith: Chrome Material, Glitch, Neon
- promptFragment: refined botanical illustration with delicate specimen-like detail

#### Anatomical Illustration (해부학 일러스트)
- role: Scaffold
- description: Analytical depiction of the internal structure, organs, muscles and bones of the human body or organisms
- build: Image(gen), SVG
- goodWith: Annotation Diagram, Cross-section View, Cutaway View
- avoidWith: Glitch, Pixel Pattern
- pending: yes

#### Medical Illustration (의학 일러스트)
- role: Niche
- description: Specialized illustration that educationally explains disease, surgery and physiological processes
- build: Image(gen)
- goodWith: Annotation Diagram, Cross-section View, Limited Palette
- avoidWith: Neon, Vaporwave
- pending: yes

#### Cartographic Illustration (지도학적 일러스트)
- role: Scaffold
- description: Map-based style that visually expresses maps, terrain, routes and positional relationships
- build: SVG
- goodWith: Limited Palette, Topographic Lines, Topographic View
- avoidWith: Clay Render, Glitch
- pending: yes
