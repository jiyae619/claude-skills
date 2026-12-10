<!-- source: vibedesignlab.net/dictionary/design-movement, extracted 2026-12-09. English by model translation; Korean names kept as aliases. Read by explore only. -->
# Design Movement: Material and metaphor stream (material-metaphor) (part 1 of 2)

## Skeuomorphism (스큐어모피즘)  `skeuomorphism`
- stream: material-metaphor
- movementStatus: style
- era: emerged: 2000.0; peak: 2010; revival: 2025
- origin: US
- oneLiner: A surface style that borrows the look of real-world objects to hint at how to operate them
- thesis: An attitude of using real material textures like leather, wood, and paper so even first-time users grasp operation intuitively.
- context: A combination of two independent axes: dimensionality (three-dimensional form) and metaphor (real-object reference). A peer-reviewed study (IJHCS 2020) ruled that the two should not be lumped together, and its empirical finding of no difference between skeuo and flat at the perceptual-motor level refuted the common belief that "flat was functionally superior and killed skeuo." Its heyday runs from Apple Aqua to iOS 6.
- visualCues: Real-material textures (leather, wood, paper); Three-dimensional gradients; Inner shadow; Bevel and emboss; Highlights
- antithesis: Flat design that puts flatness and media honesty first
- lenses: region: US (Popularized by Apple, a lineage running from early desktop GUIs.); dsFit: Low (Texture and shadow must be drawn for each item, making tokenization and scaling hard.); cost: High (Needs bitmap textures and elaborate lighting, so production cost is high.)
- crossRefs: glassmorphism; liquid-glass; flat-design
- slopRisk: Adding real-object metaphor as decoration alone, with no learning benefit, becomes a tacky skin.
- sources: {"tier": 1, "url": "https://www.sciencedirect.com/science/article/abs/pii/S1071581920300379", "note": "Kim & Lee 2020, IJHCS. Academic basis for decomposing dimensionality and metaphor."}; {"tier": 2, "url": "https://www.nngroup.com/articles/flat-design/", "note": "NN/g. Relationship to flat and chronology."}
- _notes: DR2 confirmed (3-0). Dimensionality and metaphor are independent axes, so do not lump the signature into one.

## Glassmorphism (글래스모피즘)  `glassmorphism`
- stream: material-metaphor
- movementStatus: style
- era: emerged: 2020; peak: 2021; revival: 2025
- origin: Global
- oneLiner: A surface style that gives depth and context at once with translucent glass layers
- thesis: An attitude of letting the background show through so the above-and-below relationship of layers reads at a glance.
- context: Background blur (backdrop-filter), translucency, and a fine border highlight create the impression of a glass pane floating. It came out of the skeuomorphism and Apple HIG lineage, became part of the default Dark-SaaS combination, and is revived and redefined by Apple Liquid Glass (2025).
- visualCues: Background blur (backdrop-filter); Translucent panels; Fine border highlight; Layer-overlap depth; Translucent white/black overlay
- antithesis: Flat design with opaque color fields
- lenses: region: Global (Spread simultaneously across the design community around 2020.); dsFit: Mid (Tokenization is possible, but securing contrast against the background is tricky, so an accessibility review is needed.); cost: Low (Implemented with CSS backdrop-filter; little separate asset burden.)
- crossRefs: skeuomorphism; liquid-glass; dark-saas
- slopRisk: The combination of dark background + glow + glass cards is the default that appears automatically in AI-generated UI.
- sources: {"tier": 1, "url": "https://developer.apple.com/design/human-interface-guidelines/materials", "note": "Apple HIG Materials. Lineage of glass materials."}
- _notes: Extracted in DR2, verification incomplete (spend-limit). The signature follows practical convergence.

## Neumorphism (뉴모피즘)  `neumorphism`
- stream: material-metaphor
- movementStatus: style
- era: emerged: 2019; peak: 2020; revival: None
- origin: Global
- oneLiner: Extruded and recessed surfaces that look pushed out of the background. A compromise between flat and skeuo
- thesis: An attitude of shaping tactile buttons and controls with shadows alone on a same-color background.
- context: Giving dual light-side and dark-side shadows on a same-color background makes the surface look pressed in or raised. Named and popularized by Michał Malewicz. There is in fact no quantitative evidence that it "failed because of accessibility" (see caution below).
- visualCues: Dual shadows (light side + dark side); Same color as the background; Low-contrast surface; Extruded and recessed rendering; Soft rounding
- antithesis: Flat design with clear signals
- lenses: region: Global (A trend that originated on Dribbble and in the design community.); dsFit: Low (Low contrast makes state distinction and accessibility hard, so it is unsuitable for system-wide application.); cost: Low (Implemented with CSS box-shadow in two directions.)
- crossRefs: claymorphism; skeuomorphism
- slopRisk: Overusing low-contrast controls erases whether something is clickable.
- sources: {"tier": 2, "url": "https://www.nngroup.com/articles/flat-ui-less-attention-cause-uncertainty/", "note": "NN/g. Usability cost of weak signals (mechanism is uncertain)."}
- _notes: DR6 corrected (3-0): "failed because of accessibility" lacks quantitative evidence, labeled only as common belief. NN/g weak-signifier figures have a different construct, so do not cite them as WCAG evidence for neumorphism. A neumorphic control is not an automatic WCAG violation (SC 1.4.11 requires 3:1 only when no other visual means exist).

## Claymorphism (클레이모피즘)  `claymorphism`
- stream: material-metaphor
- movementStatus: style
- era: emerged: 2021; peak: 2022; revival: None
- origin: Global
- oneLiner: A friendly surface style that reinterprets neumorphism as thick, clay-like
- thesis: An attitude of giving a friendly, playful impression with round, soft 3D blocks.
- context: Neumorphism's namer Michał Malewicz reinterpreted it in 2021 by merging clay and skeuomorphism. It is not an independent movement but a child sub-style of neumorphism. It uses an outer shadow for background separation together with a subtle inner shadow to create forms that look molded and stacked like clay.
- visualCues: Large rounded corners (24 to 32px); outer shadow + inner shadow; Stacked thick 3D blocks; Bright, highly saturated colors
- antithesis: Sharp, serious enterprise tone
- lenses: region: Global (Originated in the design community, adopted in children's and education apps.); dsFit: Mid (Rounding and shadows can be tokenized, but it only works paired with an illustration tone.); cost: Low (A combination of CSS border-radius and shadows.)
- crossRefs: neumorphism
- sources: {"tier": 2, "url": "https://blog.logrocket.com/ux-design/what-is-claymorphism-web-design/", "note": "LogRocket. Claymorphism recipe."}
- _notes: DR3 confirmed (3-0). Child sub-style of neumorphism (between-node hybrid).

## Frutiger Aero (프루티거 에어로)  `frutiger-aero`
- stream: material-metaphor
- movementStatus: style
- era: emerged: 2004; peak: 2009; revival: 2023
- origin: Global
- oneLiner: A 2000s glossy aesthetic that optimistically combined technology and nature
- thesis: An attitude of creating a bright, optimistic tech mood with water drops, sky, grass, and glass gloss.
- context: Lays a natural palette of blue, green, and yellow over glossy, reflective 3D surfaces (skeuomorphism is the key trait). There was no common name at the time of its popularity, and it was named after the fact around 2018 by Sofi Xian of CARI. That is, it is not a self-declared movement but a revival named later, and it resurfaced in early 2023 among Gen Z as a reaction against the AI boom and minimal UI.
- visualCues: Glossy, reflective 3D surfaces; Water drops, lens flare, bokeh; Natural palette of blue, green, yellow; Aurora, sky, grass
- antithesis: Cold, flat minimal UI
- lenses: region: Global (OS and consumer tech broadly in the Windows Vista and early web era.); dsFit: Low (Needs elaborate gloss rendering, so it is far from system tokenization.); cost: High (Reflection and glow asset production cost is high.)
- crossRefs: skeuomorphism; y2k-revival
- sources: {"tier": 2, "url": "https://en.wikipedia.org/wiki/Frutiger_Aero", "note": "Wikipedia + CARI. Era, after-the-fact naming, revival."}
- _notes: DR3 confirmed (3-0). Sources converge on Wikipedia + the internet aesthetics community (CARI) (B/C tier), not academic.

