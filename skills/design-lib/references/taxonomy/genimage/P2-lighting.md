<!-- source: vibedesignlab.net/dictionary/generative-image-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Generative Image Taxonomy, Part 2: Lighting

Where the light comes from, how strong, and of what quality (principle, structure)

## Portrait Lighting Setups

Standard portrait lighting patterns defined by key light position.

#### Rembrandt (렘브란트)
- role: Core
- durability: principle
- evidence: practice
- craftBasis: Key 45~60° to the side + about 45° above
- visualSignature: An inverted triangle of light, no larger than the nose, on the cheek in shadow
- promptFragment: dramatic Rembrandt lighting, triangle of light on the shadowed cheek
- goodWith: Low-key, Editorial

#### Loop (루프)
- role: Core
- durability: principle
- evidence: practice
- craftBasis: 30~45° off to the side, slightly above eye level
- visualSignature: Nose shadow points toward the corner of the mouth, cheek shadow does not touch it. The most natural default
- promptFragment: natural loop lighting, soft nose shadow

#### Split (스플릿)
- role: Support
- durability: principle
- evidence: practice
- craftBasis: Exactly 90° to the side, at face height
- visualSignature: The face is split vertically into a light half and a shadow half
- promptFragment: split lighting, half the face in shadow
- goodWith: Low-key

#### Butterfly / Paramount (버터플라이·파라마운트)
- role: Core
- durability: principle
- evidence: practice
- craftBasis: Frontal + above (about 45° down), on the same axis as the camera
- visualSignature: Symmetric butterfly shadow under the nose. Adding a fill from below makes it clamshell
- promptFragment: butterfly lighting, symmetrical shadow under the nose
- goodWith: Beauty Dish, Beauty / Cosmetic

#### Rim / Backlight (림·백라이트)
- role: Support
- durability: principle
- evidence: practice
- craftBasis: Separates the outline from behind
- visualSignature: A rim of light on the shoulder and head edges, Silhouette
- promptFragment: rim backlight separating the subject from the background

## Key & Contrast

Lighting ratio (key:fill) sets contrast. Cinematographers speak in stops (1 stop = 2:1).

#### High-key (하이키)
- role: Core
- durability: principle
- evidence: standard
- craftBasis: Lower key:fill to 1:1~2:1
- visualSignature: Even, low contrast, almost no deep shadows, bright frame
- spec: ratio=1:1-2:1
- promptFragment: high-key lighting, bright low-contrast, minimal shadows
- goodWith: High-key Clean, E-commerce / Catalog

#### Low-key (로키)
- role: Core
- durability: principle
- evidence: standard
- craftBasis: Key-dominant, minimal fill (e.g., 8:1), essential element of Chiaroscuro
- visualSignature: Deep shadows, high contrast, few midtones
- spec: ratio=About 8:1
- promptFragment: low-key lighting, deep shadows, high contrast chiaroscuro
- goodWith: Film Noir, Rembrandt

## Light Quality & Direction

Light source size and direction set shadow hardness and dimensionality. Large/diffuse source = soft shadows.

#### Soft Light (소프트 라이트)
- role: Core
- durability: principle
- evidence: standard
- craftBasis: Large/diffuse source → soft shadows. Default for still life, food, and beauty
- visualSignature: Soft shadow transitions, smooth skin
- promptFragment: soft diffused light, gentle gradual shadows
- goodWith: Beauty / Cosmetic, Food 45-degree

#### Hard Light (하드 라이트)
- role: Support
- durability: principle
- evidence: standard
- craftBasis: Small/distant source → hard shadows
- visualSignature: Crisp shadow edges, high contrast, emphasized texture
- promptFragment: hard directional light, crisp defined shadows
- pitfalls: The claim that hard light emphasizes sparkle on jewelry is a myth (tent and diffusion are the standard)

#### Side Light (측광)
- role: Support
- durability: principle
- evidence: practice
- craftBasis: Split at 90° to the side
- visualSignature: Highlight on one side, shadow on the other, texture and dimensionality
- promptFragment: side lighting at 90 degrees, textural split light

#### Backlight / Translucency (백라이트·투과)
- role: Support
- durability: principle
- evidence: practice
- craftBasis: Lit from behind for transmission and scattering
- visualSignature: Translucency of sauces and drinks, visible steam and vapor, rim
- promptFragment: backlighting, glowing translucency, visible steam
- goodWith: Beverage / Glass, Food 45-degree

## Color Temperature & Time of Day

Kelvin color temperature and time of day set the color of light. The photographic convention of warm/cool is the opposite of blackbody physics.

#### Tungsten 3200K (텅스텐 3200K)
- role: Support
- durability: principle
- evidence: standard
- craftBasis: Reference point for tungsten film and studio lamps
- visualSignature: Warm orange (if uncorrected)
- spec: kelvin=3200
- promptFragment: warm tungsten 3200K interior light

#### Daylight 5600K (데이라이트 5600K)
- role: Core
- durability: principle
- evidence: standard
- craftBasis: Reference point for overhead sunlight, electronic flash, and daylight film
- visualSignature: Neutral white light
- spec: kelvin=5600
- promptFragment: neutral daylight 5600K

#### Golden Hour (골든아워)
- role: Core
- durability: principle
- evidence: practice
- craftBasis: Low sun elevation (about 10~12°) + Rayleigh scattering
- visualSignature: Low CCT (about 2000~3500K) + long soft shadows, red and soft
- spec: kelvin=2000-3500
- promptFragment: golden hour, low warm sun, long soft shadows
- pitfalls: Fixing a single value (3000K) is a myth. Describe it as a range
- goodWith: 35mm, Lifestyle

#### Blue Hour (블루아워)
- role: Support
- durability: principle
- evidence: practice
- craftBasis: Sun about 4~8° below the horizon (nautical twilight)
- visualSignature: Cool blue dominant, adjacent to golden hour
- promptFragment: blue hour twilight, cool blue ambient light

#### Overcast / Shade (흐린 날·그늘)
- role: Support
- durability: principle
- evidence: standard
- craftBasis: Clouds act as a giant diffuser (overcast ~6500K)
- visualSignature: Soft non-directional light, weak shadows
- spec: kelvin=6500+
- promptFragment: soft overcast light, even and shadowless
- goodWith: Levitation / Floating
