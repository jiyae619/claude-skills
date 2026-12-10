<!-- source: vibedesignlab.net/dictionary/typography-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Typography Taxonomy, Part 6: Pairing & Combination

What to pair a typeface with. Korean-Latin mixing and typeface pairing

## Korean-Latin Pairing

KLREQ §7.3.2 mixed setting (섞어짜기). Corrections that mix Hangul and Latin naturally in one sentence.

#### Hangul-Latin Mixed Setting (한영 섞어짜기)  `hangul-latin-pairing`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: Typesetting that visually corrects size, baseline and weight when mixing Latin and numerals into Hangul body text. The Composite Font is the archetype of the mental model.
- aliases: 섞어짜기, Composite Font
- bestFor: Every screen where English and numerals mix into Hangul body text
- koPairing: latinScalePct=105; baselineShift=top: -0.05em; strokeMatch=If the Latin is slightly thicker, match the weight
- build: per-span wrapping, Separating font-family
- goodWith: Latin Scale Adjust, Baseline Shift Pairing

#### Latin Scale Adjustment (라틴 크기 보정)  `latin-scale-adjust`
- maturity: mainstream
- evidence: practice
- durability: principle
- description: Correcting the problem that Latin looks smaller than Hangul at the same pt. Adobe uses about 105% on the em-box basis, Typecode 80~90% on the cap-height basis. The same conclusion with different measurement bases.
- bestFor: Matching Latin size in mixed Korean-English body text
- koPairing: latinScalePct=105; basis=em-box (Adobe) / cap-height 80-90 (Typecode)
- build: Adjust Latin span font-size
- goodWith: Hangul-Latin Mixed Setting

#### Baseline Shift (pairing) (기준선 보정)  `baseline-shift-pairing`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: Hangul centers on the type body's visual center, Latin on the baseline, so Latin looks sunken. multilingual.js (peer-reviewed by the Korean Society of Typography) applies top -0.05em and letter-spacing -0.02em to Latin spans.
- bestFor: Vertical alignment of Latin and numerals in mixed Korean-English text
- koPairing: baselineShift=top: -0.05em; letterSpacing=-0.02em
- build: position: relative; top: -0.05em, letter-spacing: -0.02em
- goodWith: Hangul-Latin Mixed Setting

#### Stroke Weight Match (획 굵기 맞춤)  `stroke-weight-match`
- maturity: mainstream
- evidence: practice
- durability: principle
- description: Latin is often slightly thicker than Hangul, so weight is matched artificially to even out the texture of the text block. A visual judgment with no quantitative value.
- bestFor: Unifying the texture of mixed Korean-English text blocks
- avoidFor: Expecting a single quantitative value (varies by font)
- koPairing: strokeMatch=Visual judgment
- build: Adjust Latin span font-weight
- pending: yes

## Style Pairing

Combine two or more typefaces by contrast to build hierarchy.

#### Serif + Sans Pairing (세리프·산스 페어링)  `serif-sans-pairing`
- maturity: mainstream
- evidence: practice
- durability: principle
- description: Stylistic contrast of a serif heading with sans-serif body text (or the reverse). Myeongjo (명조) to Garald type and Gothic (고딕) to neo-humanist sans are the standard pairs.
- bestFor: Editorial, content with clear hierarchy
- styleMatch: Myeongjo (명조) to Garald, Gothic (고딕) to neo-humanist sans
- build: 2 font-family tokens
- goodWith: Style Match

#### Neo-serif + Monospace Pairing (네오세리프·모노 페어링)  `neo-serif-mono-pairing`
- maturity: emerging
- evidence: practice
- durability: trend
- description: A combination that adds a monospace for data and metadata to an elegant serif heading. Use tabular-nums together with the mono.
- bestFor: Editorial tone for tech and data products
- avoidFor: Long text where body legibility is the top priority
- openType: tabular-nums
- build: 2 font-family, font-variant-numeric: tabular-nums
- goodWith: Tabular Numbers

#### Style Match (양식 매칭)  `style-match`
- maturity: mainstream
- evidence: practice
- durability: principle
- description: A principle of matching the style, era and stroke traits of the two typefaces to pair. Numerals always follow the Latin setting.
- bestFor: Securing consistency in typeface pairing
- build: font-family selection principle
- goodWith: Serif + Sans Pairing
