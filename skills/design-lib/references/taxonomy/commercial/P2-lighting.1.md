<!-- source: vibedesignlab.net/dictionary/commercial-photographic-taxonomy v1.0, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Commercial Photographic Taxonomy, Part 2: Lighting

Three-way split of light source attributes (brightness, color, contrast), physical parameters, Reflection Management (Family of Angles), role-based lights, lighting ratio

## Universal functions of lighting (Parent frame)

#### shadow (function) (그림자 생성)
- definition: Primary function of lighting. Defines form through the shadows that light creates
- spec: Depends on angle and size parameters
- visualSignature: Directional boundary between light and dark areas
- promptFragment: directional light casting defining shadows
- verification: Probable (A) [C1]
- status: probable

#### separation (function) (분리)
- definition: Gives the subject three-dimensionality through light-dark contrast and separates it from the background
- spec: Quantified by lighting ratio
- visualSignature: The subject outline stands out from the background
- promptFragment: rim separation from background, dimensional depth
- verification: Probable (A) [C1]
- status: probable

#### fill (function) (채움)
- definition: Determines mood by how visible the inside of the shadows is
- spec: The lower the lighting ratio, the stronger the fill
- visualSignature: Controls visibility of shadow detail
- promptFragment: shadow fill controlling mood and detail
- verification: Probable (A) [C1]
- status: probable

## Role-based lights

#### key light / main light (주광)
- definition: Main light source that sets exposure. Its intensity, color and angle determine the whole shot design. A frame can contain multiple keys
- spec: Workshop measured example: 40fc per key → ISO500 T4
- visualSignature: Dominant directionality, determines highlight position
- promptFragment: dominant key light defining exposure and mood
- verification: Probable (A) [C2]
- status: probable

#### fill light (보조광)
- definition: Auxiliary light that illuminates the shaded side to lower contrast. At most half the key's brightness, softer
- spec: 1.5~3 stops below key (practice), half output (1 stop, three-point definition)
- visualSignature: Shadow detail survives, chiaroscuro eased
- promptFragment: soft fill light lifting shadows, reduced contrast
- verification: Confirmed (A) [C3][C4][C20]
- status: confirmed

#### back light (백라이트)
- definition: Lights from behind the subject to create a rim of light that separates it from the background
- spec: Rim is 1~2 stops brighter than key
- visualSignature: Highlights outlining shoulders and head
- promptFragment: back light rim separating subject from background
- verification: Probable (A) [C5]
- status: probable

#### rim light (림 라이트)
- definition: Thin rim of light on the side of the face and contour. Occurs when the angle between the key and the camera-subject axis is >90°
- spec: Angle threshold >90°, key+1~2 stops
- visualSignature: Bright line along the Silhouette edge
- promptFragment: thin rim light outlining profile edge
- verification: Probable (A) [C5]
- status: probable

#### hair light (헤어 라이트)
- definition: Lights the top of the hair to separate the crown and hair gloss
- spec: pending
- visualSignature: Highlight on top of the hair
- promptFragment: hair light glinting on top of head
- verification: pending
- status: pending-pool

#### shoulder light (숄더 라이트)
- definition: Alias for back light. Separates the shoulder line
- spec: pending
- visualSignature: Bright line on the shoulder contour
- promptFragment: shoulder edge light
- verification: pending
- status: pending-pool

#### kicker (키커)
- definition: Narrow reflective highlight on the cheek and jawline from low rear-side
- spec: pending (rear 45~135° estimated)
- visualSignature: Narrow glossy band on the side of the face
- promptFragment: kicker light grazing cheekbone from behind
- verification: pending
- status: pending-pool

#### background light (배경광)
- definition: Lights background elements to remove background shadows and add depth (4th light of four-point)
- spec: pending
- visualSignature: Raises background tone, separates tone from the subject
- promptFragment: background light adding depth behind subject
- verification: pending
- status: pending-pool

#### cross-key / inside cross-keys (크로스 키)
- definition: Arrangement in which two people serve as each other's key/back by crossing. Inside cross-keys cause rim (>90°)
- spec: Angle >90°
- visualSignature: Mutual rim in dialogue scenes
- promptFragment: cross-key setup with wrap-around rim
- verification: Probable (B) [C5]
- status: probable

#### flat lighting / on-axis (플랫 라이트)
- definition: Light coming from the same line as the lens axis (on-axis). On-camera flash is the typical example
- spec: Camera axis 0°
- visualSignature: Even and flat, shadows eliminated
- promptFragment: flat on-axis frontal light, no modeling
- verification: pending
- status: pending-pool

#### clamshell (클램셸)
- definition: Clamshell arrangement of an upper key + lower fill (reflector/source). Standard for beauty
- spec: Lower fill is 2~3 stops below key
- visualSignature: Soft frontal light + under-chin fill, removes under-eye shadows
- promptFragment: clamshell beauty lighting, soft even face
- verification: Probable (B) [C20]
- status: probable

## Light quality: Hard vs Soft (Physics)

#### hard light (하드 라이트)
- definition: Light source small relative to the subject. The farther a small source is placed, the harder
- spec: Sun = 0.5° point source in the sky
- visualSignature: Sharp shadow edges, High Contrast, emphasized texture and detail, strong directionality
- promptFragment: hard light, crisp sharp-edged shadows, high contrast, textured
- verification: Confirmed (A) [C8][C9][C11]
- status: confirmed

#### soft light (소프트 라이트)
- definition: Light source large relative to the subject. The closer it is placed, the softer
- spec: The larger the relative size, the softer
- visualSignature: Wraps around objects, long gentle shadow transitions, low contrast, weak directionality (sourceless)
- promptFragment: soft light wrapping subject, gradual shadow transition, low contrast
- verification: Confirmed (A) [C8][C9][C10]
- status: confirmed

#### relative source size (상대 광원 크기)
- definition: Variable that decides soft/hard. The angular size of the source as seen from the subject
- spec: A 20'x20' source is still a small source at 100' distance
- visualSignature: The same source shifts hard↔soft with distance
- promptFragment: apparent source size relative to subject
- verification: Probable (A) [C8]
- status: probable

#### shadow edge transfer (그림자 가장자리 전환)
- definition: Width and character of the transition between light and shadow. Axis that defines light quality
- spec: The wider, the softer
- visualSignature: Degree of blur at the shadow edge
- promptFragment: shadow edge transition width
- verification: Probable (A) [C8]
- status: probable

#### wrap (랩(감쌈))
- definition: Property of soft light wrapping around curved surfaces
- spec: pending quantification
- visualSignature: Light wraps around to the side of the face
- promptFragment: light wrapping around the face
- verification: Probable (B) [C9][C24]
- status: probable

#### diffusion (디퓨전)
- definition: A diffuser larger than the source enlarges the effective source area. Softer the farther it is from the source
- spec: Attaching it to the lens face alone leaves quality unchanged
- visualSignature: Soft diffused light
- promptFragment: large diffusion frame softening the source
- verification: Probable (A) [C10]
- status: probable

#### falloff / inverse-square (감쇠·역제곱)
- definition: I=1/d². Doubling the distance = 1/4 (2 stops), ×√2 = 1 stop. **Note: soft/large sources fall off more gently than inverse square**
- spec: 1K open-face: 4'=1000fc, 8'=250fc
- visualSignature: The closer the source, the steeper the tonal falloff
- promptFragment: steep light falloff near source
- verification: Probable (B), but note that the R1 exception clause reverses this (see Chapter 4)
- status: probable
