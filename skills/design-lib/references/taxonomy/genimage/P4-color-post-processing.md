<!-- source: vibedesignlab.net/dictionary/generative-image-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Generative Image Taxonomy, Part 4: Color & Post-Processing

What film or grade the color comes from (principle, structure)

## Film Stock Signatures

Color, grain, and latitude signatures of representative film stocks. Only FLUX and Midjourney faithfully reflect branded stock names.

#### Cinestill 800T (시네스틸 800T)
- role: Core
- durability: principle
- evidence: standard
- craftBasis: Remove the remjet from Kodak Vision3 500T → light reflects off the base and re-exposes the red layer
- visualSignature: Red halation around bright light sources, tungsten 3200K night
- spec: kelvin=3200; iso=800
- promptFragment: shot on Cinestill 800T, tungsten balance, red halation around lights
- modelSupport: Strong in FLUX and Midjourney / Nano Banana and GPT substitute with description
- goodWith: Blue Hour, Filmic / Vintage

#### Kodak Portra 400 (코닥 포트라 400)
- role: Core
- durability: principle
- evidence: standard
- craftBasis: Daylight color negative, wide latitude
- visualSignature: Warm skin tones, soft saturation
- spec: iso=400
- promptFragment: shot on Kodak Portra 400, warm natural skin tones
- goodWith: Editorial, Lifestyle

#### Kodak Ektar 100 (코닥 엑타 100)
- role: Support
- durability: principle
- evidence: standard
- craftBasis: Slowest ISO, high saturation
- visualSignature: High saturation, high sharpness, fine grain
- spec: iso=100
- promptFragment: shot on Kodak Ektar 100, vivid saturated color

#### Fuji Pro 400H (후지 프로 400H)
- role: Support
- durability: principle
- evidence: standard
- craftBasis: Daylight, tends toward cool tones
- visualSignature: Soft pastel and cyan-green tint
- spec: iso=400
- promptFragment: shot on Fujifilm Pro 400H, soft cool pastel tones

## Grading Looks

Post-processing looks. Some are principles, some are overused clichés (trend).

#### Bleach Bypass (블리치 바이패스)
- role: Support
- durability: principle
- evidence: standard
- craftBasis: Skip the bleach step partially or fully → silver grains remain (black-and-white overlaid on color)
- visualSignature: Low saturation and deep blacks, increased contrast and grain. Usually 1 stop under
- promptFragment: bleach bypass look, desaturated with crushed blacks and grain
- goodWith: Low-key, Film Noir

#### Teal-Orange (틸-오렌지)
- role: Niche
- durability: trend
- evidence: practice
- craftBasis: Skin = orange, complement = teal. Overused since the DI era
- visualSignature: Contrast of orange skin against a cyan-green background
- promptFragment: teal and orange color grade
- pitfalls: Overused cliché. Use with restraint or avoid

#### Day-for-Night (데이포나이트)
- role: Niche
- durability: principle
- evidence: practice
- craftBasis: Shot in daytime and graded to look like night
- visualSignature: Blue underexposed night feel
- pending: yes

## Color Standards & Control

Standard vocabulary for color pipelines. Used more as workflow metadata than in prompts, but valid for specifying intent.

#### ASC CDL (ASC CDL)
- role: Niche
- durability: principle
- evidence: standard
- craftBasis: ASC Technology Committee 2007. Slope/Offset/Power + Saturation, XML for interchange
- visualSignature: Interchange unit for primary color correction

#### ACES (ACES)
- role: Niche
- durability: principle
- evidence: standard
- craftBasis: AMPAS standard (16-bit OpenEXR, about 25 stops). The ASC runs the ACES committee
- visualSignature: Scene-referred color pipeline

#### LUT (LUT)
- role: Support
- durability: principle
- evidence: practice
- craftBasis: Input→output color mapping table
- visualSignature: Consistent look application
- promptFragment: graded with a cinematic LUT
- pending: yes
