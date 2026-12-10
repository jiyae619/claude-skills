<!-- source: vibedesignlab.net/dictionary/visual-asset-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Visual Asset Taxonomy, Part 2: Structure

From what viewpoint and arrangement it is shown

## Projection & Structural View

Spatial expression that decides from what viewpoint and projection to show an object. Includes Isometric, Orthographic and section views.

#### Isometric (아이소메트릭)
- role: Core
- description: Isometric projection in which the three axes appear at equal proportion
- visual: 3D structure · little perspective distortion · suited to explaining systems
- build: SVG, Three.js, CSS
- goodWith: Flat Fill, Isometric Illustration, Technical Line
- promptFragment: isometric projection showing structured layers without dramatic perspective distortion

#### Axonometric (축측 투영)
- role: Scaffold
- description: Parent category of projections that show a solid along multiple axes without perspective
- build: SVG
- goodWith: Isometric, Technical Line
- pending: yes

#### Orthographic (정투영)
- role: Core
- description: Technical drafting projection that shows one face of an object flat, without distortion
- visual: Drawing-style front view · dimensional accuracy · calm structure
- build: SVG
- goodWith: Blueprint Line, Measurement Diagram, Technical Line
- promptFragment: orthographic technical view with no perspective distortion

#### Oblique Projection (사투영)
- role: Support
- description: Projection that keeps frontal proportions and shows the depth axis obliquely
- build: SVG
- goodWith: Technical Line
- pending: yes

#### Eye Level (아이 레벨)
- role: Core
- description: Eye-level front angle. Friendly and natural default
- build: Image(gen)
- goodWith: Centered, Realistic, Soft Light
- pending: yes

#### Bird's Eye View (조감/탑다운)
- role: Core
- description: Straight-down/high-angle viewpoint. Whole structure/pattern. Includes food shooting
- build: Image(gen), SVG
- goodWith: Centered, Grid-Based
- pending: yes

#### Worm's Eye View (극저각)
- role: Support
- description: Extreme Worm's Eye View looking up. Imposing, grand, architectural scale
- build: Image(gen)
- goodWith: Full Bleed, Hard Light
- pending: yes

#### Aerial/Drone (항공/드론)
- role: Support
- description: Aerial shooting viewpoint. City/nature patterns, wide scale
- build: Image(gen)
- goodWith: Deep Focus, Full Bleed
- pending: yes

#### Over-the-Shoulder (어깨 너머)
- role: Support
- description: Over-the-Shoulder viewpoint. Subject in context, app usage scenes
- build: Image(gen)
- goodWith: Shallow Depth of Field
- pending: yes

#### One-Point Perspective (1점 투시)
- role: Support
- description: Single vanishing point. Depth of tunnels and corridors, draws focus
- build: Image(gen)
- goodWith: Full Bleed, High Contrast
- pending: yes

#### Flat (2D) (2D 평면)
- role: Core
- description: Fully flat with no depth. Default for icons, patterns and UI elements
- build: SVG, CSS
- goodWith: Flat Fill, Grid-Based, Monoline
- pending: yes

#### Plan View (평면도)
- role: Core
- description: Drawing-style viewpoint looking down on an object from above
- build: SVG
- goodWith: Blueprint Line, Technical Line
- pending: yes

#### Elevation View (입면도)
- role: Support
- description: Drawing-style expression showing an object's front or side by perpendicular projection
- build: SVG
- goodWith: Orthographic, Technical Line
- pending: yes

#### Top-down View (탑다운 뷰)
- role: Core
- description: Viewpoint looking straight down at an object. Suited to maps and data maps
- build: SVG, Canvas
- goodWith: Bird's Eye View, Grid-Based
- pending: yes

#### Cutaway View (컷어웨이 뷰)
- role: Core
- description: Explanatory visualization that cuts away part of an object to show its internal structure at the same time
- visual: Exposed internal structure · explanatory cutaway · educational clarity
- build: SVG, Hybrid
- goodWith: Annotation Diagram, Cross-section View, Technical Illustration
- promptFragment: cutaway view revealing internal layers and hidden structure

#### Cross-section View (단면도)
- role: Core
- description: Expression that cuts an object along a specific plane to show its internal cross-section structure
- build: SVG
- goodWith: Cutaway View, Hatching, Technical Illustration
- pending: yes

#### Exploded View (분해도)
- role: Core
- description: Shows assembly structure and relationships by separating parts and floating them apart
- visual: Separated parts · assembly structure · product internal logic
- build: SVG, Three.js
- goodWith: Annotation Diagram, Isometric, Technical Illustration
- promptFragment: exploded view with separated components and clear assembly relationships

#### X-ray View (엑스레이 뷰)
- role: Core
- description: Expression as if seeing the interior structure through the exterior
- build: SVG
- goodWith: Monochrome, Transparent View, Wireframe Line
- pending: yes

#### Transparent View (투명 뷰)
- role: Core
- description: Renders the outer shell or surface translucent to reveal inner layers
- visual: Overlapping interior · translucent layers · system see-through
- build: SVG, CSS, Three.js
- goodWith: Frosted Glass Material, X-ray View
- promptFragment: transparent layered view revealing internal systems through translucent surfaces

#### Macro View (매크로 뷰)
- role: Support
- description: Magnifies an object very closely to emphasize texture, structure and detailed form
- build: Image(gen)
- goodWith: Detailed, Shallow Depth of Field
- pending: yes

#### Microscopic View (현미경 뷰)
- role: Support
- description: Magnifies fine structures, cells, particles and material patterns like a microscope
- build: Image(gen), Canvas
- goodWith: Point Cloud, Voronoi Cells
- pending: yes

#### Topographic View (지형도식 뷰)
- role: Core
- description: Expresses terrain or surface structure centered on contour lines and elevation information
- build: SVG, Canvas
- goodWith: Monoline, Topographic Lines, Topographic Pattern
- pending: yes

#### Shallow Depth of Field (얕은 심도)
- role: Core
- description: Sharp subject + background Blur (Bokeh). Subject separation
- build: Image(gen)
- goodWith: Bokeh, Soft Light
- pending: yes

#### Deep Focus (딥 포커스)
- role: Support
- description: Sharp from foreground to background. For information delivery
- build: Image(gen)
- goodWith: Crisp/Clean, Landscape Photography
- pending: yes

#### Tilt-Shift (틸트시프트)
- role: Niche
- description: Selective Blur miniature effect
- build: Image(gen)
- goodWith: Bird's Eye View, Blur
- pending: yes
