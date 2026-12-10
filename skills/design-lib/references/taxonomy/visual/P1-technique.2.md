<!-- source: vibedesignlab.net/dictionary/visual-asset-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Visual Asset Taxonomy, Part 1: Technique

How it appears to be made

## Digital Illustration

Modern illustration styles drawn with digital tools, such as vector and flat. Apply cleanly to both screen and print.

#### Vector Illustration (벡터 일러스트)
- role: Core
- description: Based on mathematical curves. Crisp outlines, solid fill, infinite scaling
- build: SVG
- goodWith: Clean Vector Line, Flat Fill, Limited Palette
- avoidWith: Film Grain, Ink Bleed
- pending: yes

#### Flat Design (플랫 디자인)
- role: Core
- description: Pure flat color planes and geometric shapes with no gradients or shadows
- build: SVG, CSS
- goodWith: Flat Fill, Grid-Based, Limited Palette, Monoline
- avoidWith: Cross-hatching, Embossed Surface, Film Grain
- pending: yes

#### Isometric Illustration (아이소메트릭 일러스트)
- role: Core
- description: 30° axonometric projection. Three faces at equal proportion with no perspective distortion
- build: SVG, CSS, Three.js
- goodWith: Clean Vector Line, Flat Fill, Isometric, Limited Palette
- avoidWith: Film Grain, Ink Bleed
- pending: yes

#### Pixel Art (픽셀 아트)
- role: Core
- description: Pixel-by-pixel handwork. 8bit/16bit constraints, dithering. Retro game aesthetic
- build: SVG, Canvas
- goodWith: Dithered Shading, Grid-Based, Limited Palette, Pixel Pattern
- avoidWith: Blur, Gradient Shading, Watercolor
- pending: yes

#### Concept Art (컨셉 아트)
- role: Core
- description: Film/game digital painting. Cinematic mood
- build: Image(gen)
- goodWith: Full Bleed, High Contrast, Stylized
- pending: yes

#### Editorial Illustration (에디토리얼 일러스트)
- role: Core
- description: Article illustration. Metaphorical, medium-detail painterly touch
- build: Image(gen), SVG
- goodWith: Asymmetric, Duotone, Grainy Gradient, Stylized
- pending: yes

#### Children's Book Illustration (동화 일러스트)
- role: Core
- description: Soft forms, warm palette, rounded characters
- build: Image(gen)
- goodWith: Pastel, Soft Shading, Stylized
- avoidWith: Blueprint Line, Glitch, High Contrast
- pending: yes

#### Sticker Art (스티커 아트)
- role: Support
- description: Die-cut white border, glossy fill. Sticker pack aesthetic
- build: SVG
- goodWith: Clean Vector Line, Flat Fill, Stylized
- avoidWith: Cross-hatching, Film Grain
- pending: yes

#### Fashion Illustration (패션 일러스트)
- role: Niche
- description: Slender proportions, gesture-focused, emphasized costume detail
- build: Image(gen)
- goodWith: Desaturated, Hand-drawn Line, Stylized
- pending: yes

#### Geometric Illustration (기하학적 일러스트)
- role: Support
- description: Combination of basic shapes. Modular, abstract
- build: SVG, CSS
- goodWith: Flat Fill, Grid-Based, Limited Palette, Simplified
- avoidWith: Hand-drawn Line, Ink Bleed
- pending: yes

#### Infographic (인포그래픽)
- role: Core
- description: Icons + arrows + typography + charts. Visual summary of data/process
- build: SVG, Hybrid
- goodWith: Flat Fill, Grid-Based, Limited Palette, Simplified
- avoidWith: Film Grain, Ink Bleed
- pending: yes

#### Blueprint (블루프린트)
- role: Support
- description: White lines + blue background. Technical drawing style, dimension lines and annotations
- build: SVG
- goodWith: Blueprint Grid Pattern, Blueprint Line, Monoline, Technical Line
- avoidWith: Pastel, Warm, Watercolor
- pending: yes

#### Iconography (아이콘/픽토그램)
- role: Core
- description: Simplified symbol of a single concept. Universal symbol, minimal detail, instantly recognizable
- build: SVG
- goodWith: Clean Vector Line, Flat Fill, Monoline, Simplified
- avoidWith: Cross-hatching, Film Grain
- pending: yes

## Anime & Cartoon

Cel shading, character proportions and panel styles specific to anime and comics.

#### Anime (애니메이션)
- role: Core
- description: Japanese anime style. Large eyes, Cel Shading, expressive linework
- build: Image(gen)
- goodWith: Cel Shading, Neon/Vivid, Outline Drawing
- pending: yes

#### Manga (만화)
- role: Core
- description: Black-and-white Japanese manga. Screentone midtones, panel grid
- build: Image(gen)
- goodWith: Hatching, Monochrome, Outline Drawing, Screentone
- pending: yes

#### Cel Shading (셀 셰이딩)
- role: Core
- description: Flat shadows in 2 to 3 steps with distinct boundaries. A 2D feel even in 3D
- build: Image(gen), Three.js
- goodWith: Flat Fill, Limited Palette, Outline Drawing
- avoidWith: Film Grain, Gradient Shading
- pending: yes

#### 90s Anime (90년대 애니메이션)
- role: Support
- description: VHS-era colors, Film Grain. Akira/Ghost in the Shell mood
- build: Image(gen)
- goodWith: Desaturated, Film Grain, Scanline
- pending: yes

#### Pixar-style 3D (픽사 스타일 3D)
- role: Core
- description: Stylized CGI. Subsurface skin, exaggerated proportions
- build: Image(gen)
- goodWith: Pastel, Soft Shading, Stylized
- pending: yes

#### Classic 2D Animation (클래식 2D 애니)
- role: Support
- description: Flowing lines, watercolor backgrounds, classic character proportions
- build: Image(gen)
- goodWith: Outline Drawing, Pastel, Watercolor
- pending: yes

#### Western Cartoon (서양 카툰)
- role: Support
- description: Bold outlines, exaggerated expressions, primary-color palette
- build: Image(gen), SVG
- goodWith: Flat Fill, Neon/Vivid, Outline Drawing
- pending: yes

#### Comic Book Art (코믹북 아트)
- role: Core
- description: Bold ink outlines + halftone shading + dynamic panels
- build: Image(gen)
- goodWith: Halftone Shading, High Contrast, Outline Drawing
- pending: yes
