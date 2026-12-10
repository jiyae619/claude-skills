<!-- source: vibedesignlab.net/dictionary/design-taxonomy v0.5, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Design Taxonomy, Part 4: Layout, typography, color

A system of spatial arrangement and visual expression

## Grid Systems (Structural framework for content placement)

Structural framework for content placement

#### Bento Grid
- description: Boxes of various sizes fit together like a puzzle
- whenToUse: Product feature intro, SaaS landing, portfolio
- example: Apple, Notion, Framer

#### Card Grid
- description: Repeated cards of equal size
- whenToUse: E-commerce product lists, galleries, feeds
- example: Dribbble, online shops

#### Masonry
- description: Pinterest style, variable height
- whenToUse: Image galleries, UGC feeds, portfolios
- example: Pinterest, Unsplash

#### 12-Column
- description: Responsive standard, Flexbox/Grid
- whenToUse: Most responsive websites
- example: Bootstrap, Tailwind

#### Broken Grid
- description: Intentional Asymmetric, element Overlap / Off-grid
- whenToUse: Creative agencies, art/fashion
- example: Design studios, artists

## Page layout patterns (Overall page structure and eye flow)

Patterns that determine the overall page structure and eye flow

#### Hero + scroll
- description: Large hero → content below
- whenToUse: Landing pages, product intros, marketing sites

#### Split Screen
- description: Screen split in two, image + text
- whenToUse: Fashion, comparison, presenting two choices

#### Asymmetric Split
- description: Uneven split (60/40, 70/30), guides the eye
- whenToUse: Emphasizing key content, dynamic feel

#### Z-Pattern
- description: Z-pattern eye flow
- whenToUse: Image-centered landing, concise pages

#### F-Pattern
- description: F-pattern eye flow
- whenToUse: Text-centered pages, blogs, documents

#### Full-Bleed
- description: Edge to edge with no Negative Space
- whenToUse: Immersion, emphasis on images/video

#### Single Column
- description: Single column, focused reading
- whenToUse: Articles, blog posts, landing

## Typography (A system of visual expression for text)

A system of visual expression for text

### Core trends (continuing + evolving)

#### Oversized Display
- description: 48-120px+ large Headline. Evolving toward text replacing the hero image
- whenToUse: Hero sections, brand statements, text-only landing

#### Variable Fonts
- description: Multi-axis control of weight/width/slant etc. in a single file. Adopted by 40% of websites
- whenToUse: When using 3+ weights, responsive, dynamic UI, performance matters

#### High-Contrast Serif
- description: Serif with strong Weight Contrast. Coincides with luxury brands' return to heritage
- whenToUse: Editorial, luxury, fashion

#### Neo-Grotesque Sans
- description: Modern sans-serifs such as Inter, Satoshi, Geist Sans. Dominates 93% of SaaS
- whenToUse: SaaS, tech, general-purpose UI, productivity tools

#### Kinetic Typography
- description: Moving text. Barrier to entry drops sharply as GSAP becomes free (2025.04)
- whenToUse: Hero sections, interactive branding, scroll-based storytelling

### Emerging trends

#### Anti-AI Humantouch Type
- description: Intentional imperfection, wobbly outlines, risograph texture, "wrong" letter-spacing
- whenToUse: Creative agencies, fashion, indie brands, when differentiation is needed

#### Fluid Typography (clamp)
- description: Viewport-responsive font size with CSS clamp(). A rem + vw combination is required
- whenToUse: All responsive web. The technical basis for implementing Oversized Display

#### CSS text-wrap: balance
- description: Automatic line-break balancing for headings/short text
- whenToUse: Headings, Card Title, CTA text

#### CSS text-wrap: pretty
- description: Prevents orphans (single trailing words) in Body text
- whenToUse: Blog Body, articles, long text

#### AI Font Search
- description: Font search in natural language. Covers 250K+ fonts
- whenToUse: Font selection workflow. Cuts creative time by up to 35%

#### COLRv1 Color Fonts
- description: Next-generation color fonts supporting gradients and blending modes
- whenToUse: Limited to Display/decorative use. Production use is restricted by lack of Safari support

#### Exaggerated Hierarchy
- description: Extreme juxtaposition of a 120px+ Headline and 10-12px micro text
- whenToUse: Fashion, Editorial, creative landing

## Color strategy (The role of color in UI and rules for applying it)

The role of color in UI and rules for applying it

### 60-30-10 Rule

#### 60% Dominant
- description: Background, empty space, surface

#### 30% Secondary
- description: Card background, navigation, section dividers

#### 10% Accent
- description: CTA button, link, notification badge, focus state

### Color harmony

#### Monochromatic
- description: Minimal SaaS, portfolio
- whenToUse: Refined, focused

#### Analogous
- description: Nature/wellness apps, friendly B2C
- whenToUse: Harmony, comfort

#### Complementary
- description: CTA emphasis, gamification
- whenToUse: Energy, contrast

#### Split-Complementary
- description: Most websites
- whenToUse: Balanced contrast

## Combination recipes (Practical combinations of movement + layout + typography)

Practical combinations of movement + layout + typography

#### SaaS landing
- description: Flat + Corporate
- layout: Bento Grid + Hero
- typography: Inter + Oversized Display

#### Creative agency
- description: Neubrutalism
- layout: Broken Grid
- typography: Space Grotesk + Kinetic

#### E-commerce
- description: Material / Flat
- layout: Card Grid + F-Pattern
- typography: System UI + Clear Hierarchy

#### Tech blog
- description: Swiss / Editorial
- layout: Single Column + F-Pattern
- typography: Serif Headline + Sans Body

#### Premium product
- description: HIG + Glassmorphism
- layout: Full-Bleed Hero + Bento
- typography: SF Pro / Playfair

#### Fintech app
- description: Material + Neumorphism
- layout: Card Grid
- typography: Inter + High Contrast
