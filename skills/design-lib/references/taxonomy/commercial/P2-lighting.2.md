<!-- source: vibedesignlab.net/dictionary/commercial-photographic-taxonomy v1.0, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Commercial Photographic Taxonomy, Part 2: Lighting

Three-way split of light source attributes (brightness, color, contrast), physical parameters, Reflection Management (Family of Angles), role-based lights, lighting ratio

## Lighting ratio / quantified contrast

#### lighting ratio (조명비)
- definition: (key+Σfill):Σfill. The higher, the higher the contrast
- spec: Key 200fc + fill 100fc = 3:1. Lighting ratio = 2^(stop difference)
- visualSignature: Brightness gap between highlights and shadows
- promptFragment: X:1 lighting ratio
- verification: Probable (A) [C6]
- status: probable

#### key-to-fill ratio (키-필 비율)
- definition: key:fill convention (two incident-light readings). Numbers differ from the ASC (key+fill):fill formula
- spec: Both notation conventions must be stated
- visualSignature: Similar to the above, differing measurement convention
- promptFragment: key-to-fill ratio measured
- verification: Probable (A) [C7]
- status: probable

#### 2:1 (1-stop) (2대1 저대비)
- definition: Lighting ratio with a 1-stop difference
- spec: 2^1
- visualSignature: Soft low contrast, shallow shadows
- promptFragment: 2:1 ratio, gentle low-contrast portrait
- verification: Probable (A) [C6]
- status: probable

#### 3:1 (comedy look) (3대1 코미디 룩)
- definition: key:fill 3:1, low-contrast sitcom tone ('Laverne & Shirley')
- spec: key:fill convention
- visualSignature: Bright, flat, cheerful
- promptFragment: bright low-contrast sitcom lighting
- verification: Probable (B) [C7]
- status: probable

#### 4:1 (2-stop) (4대1 자연 대비)
- definition: 2-stop difference, natural portrait contrast
- spec: 2^2
- visualSignature: Distinct but preserves shadow detail
- promptFragment: 4:1 natural portrait contrast
- verification: Probable (A) [C6]
- status: probable

#### 8:1 (dramatic) (8대1 드라마틱)
- definition: Bright but modeling survives and the black reference (hair) is kept
- spec: key:fill convention
- visualSignature: Strong dimensionality, black shadows preserved
- promptFragment: 8:1 dramatic modeling, deep blacks
- verification: Probable (B) [C7]
- status: probable

#### no-fill (foreboding) (무필·불길)
- definition: Fill omitted, shadows completely eliminated
- spec: Maximum lighting ratio
- visualSignature: Ominous and tense, black volumes at night
- promptFragment: no fill, ominous deep shadows
- verification: Probable (A) [C7]
- status: probable

#### high-key (하이키)
- definition: Low lighting ratio, bright tones dominate, minimal shadows
- spec: pending (quantification unconfirmed, typically ≤2:1)
- visualSignature: Bright and radiant, almost no shadow areas
- promptFragment: high-key bright airy lighting, minimal shadow
- verification: pending
- status: pending-pool

#### low-key (로우키)
- definition: High lighting ratio, shadows dominate, dramatic light and dark
- spec: High Contrast, extreme black-and-white film type
- visualSignature: Selective highlights on a dark frame
- promptFragment: low-key dramatic lighting, dominant shadow
- verification: Probable (B) [C21]
- status: probable

## Portrait lighting setups

#### Rembrandt lighting (렘브란트)
- definition: Creates a triangle of light under the eye on the shadow side. Photographic realization of chiaroscuro
- visualSignature: Thumb-sized triangular patch under the eye, dramatic dimensionality
- promptFragment: Rembrandt lighting, triangular cheek highlight, dramatic
- verification: Probable (B) [C15]
- status: probable

#### Rembrandt patch (렘브란트 패치)
- definition: Signature triangle. Has geometric specifications
- visualSignature: Bright triangle on the shadow cheek
- promptFragment: small triangular light patch under eye
- verification: Probable (B) [C15]
- status: probable

#### butterfly / paramount (버터플라이·파라마운트)
- definition: Frontal on-axis upper key, symmetric butterfly shadow under the nose
- visualSignature: Butterfly-shaped symmetric shadow right under the nose, glamour
- promptFragment: butterfly lighting, symmetrical under-nose shadow, glamour
- verification: Probable (B) [C16]
- status: probable

#### loop lighting (루프)
- definition: Small loop shadow beside the nose. Stops just short of the cheek
- visualSignature: Short loop shadow beside the nose (not touching the cheek)
- promptFragment: loop lighting, small nose-side loop shadow
- verification: Probable (B) [C17]
- status: probable

#### split lighting (스플릿)
- definition: Splits the face 50/50 into light and dark
- visualSignature: Half the face in light, half in shadow, intense
- promptFragment: split lighting, half face lit half in shadow
- verification: Probable (B) [C18]
- status: probable

#### broad lighting (브로드)
- definition: Lights the cheek nearer the camera. The face looks wider
- visualSignature: Wide lit area, features softened
- promptFragment: broad lighting, near cheek lit, fuller face
- verification: Probable (B) [C19]
- status: probable

#### short lighting (쇼트)
- definition: Lights the cheek farther from the camera. The face looks slimmer, with depth
- visualSignature: Narrow lit area, slim, dimensional
- promptFragment: short lighting, far cheek lit, slimming depth
- verification: Probable (B) [C19]
- status: probable

#### catchlight (캐치라이트)
- definition: Reflection of the light source in the pupil. Indicator of life
- visualSignature: Position of the sparkle in the eye
- promptFragment: catchlight at 10 o'clock in the eyes
- verification: Probable (B) [C20]
- status: probable
