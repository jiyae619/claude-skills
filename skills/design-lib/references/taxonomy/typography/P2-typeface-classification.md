<!-- source: vibedesignlab.net/dictionary/typography-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Typography Taxonomy, Part 2: Typeface Classification

What kind of typeface is this? Vox-ATypI (Latin) is kept only as descriptive metadata that ATypI deprecated in 2021

## Latin Classification (Vox-ATypI)

The Vox-ATypI classification vocabulary. ATypI officially deprecated it on 2021-04-27 and, as of 2025-11, has published no replacement. It remains valid only as a keyword for specifying typeface tone.

#### Humanist / Venetian Serif (휴머니스트 세리프)  `humanist-serif`
- maturity: foundational
- evidence: standard
- durability: principle
- voxClass: Humanist
- description: Venetian origin in the 15th century, low stroke contrast, slanted axis. For warm body text.
- bestFor: Long-form body text, humanities books, warm editorial
- avoidFor: Data-dense UI, tiny captions
- fontStack: style=serif
- build: font-family (Jenson type)
- goodWith: Body Tier

#### Garalde Serif (개럴드 세리프)  `garalde-serif`
- maturity: foundational
- evidence: standard
- durability: principle
- voxClass: Garalde
- description: Garamond and Caslon type, 16th-17th century, elegant with medium contrast. For books and long-form body text.
- bestFor: Books, long-form body text
- fontStack: style=serif
- openType: oldstyle-nums
- build: font-family (Garamond type), font-variant-numeric: oldstyle-nums
- styleMatch: Pairs with Hangul Myeongjo (명조) Batang (바탕)
- goodWith: Myeongjo

#### Transitional Serif (트랜지셔널 세리프)  `transitional-serif`
- maturity: foundational
- evidence: standard
- durability: principle
- voxClass: Transitional
- description: Baskerville type, vertical axis, medium contrast. Works for both body text and headings.
- bestFor: Newspaper and magazine body text, works for both headings and body
- fontStack: style=serif
- build: font-family (Baskerville type)

#### Didone Serif (디돈 세리프)  `didone-serif`
- maturity: foundational
- evidence: standard
- durability: principle
- voxClass: Didone
- description: Bodoni and Didot type, extreme stroke contrast, thin hairline serifs. For large display only.
- bestFor: Fashion and luxury headlines, large display
- avoidFor: Body text, low resolution and small sizes (hairlines vanish)
- fontStack: style=serif
- opticalSize: Large sizes only
- build: font-family (Bodoni type), optical sizing
- goodWith: Display Tier, Stroke Contrast

#### Slab Serif (슬랩 세리프)  `slab-serif`
- maturity: mainstream
- evidence: standard
- durability: principle
- voxClass: Mechanistic
- description: Geometric thick serifs. Strong headlines and posters.
- bestFor: Emphasis headlines, posters
- avoidFor: Delicate body text
- fontStack: style=serif
- build: font-family, font-weight (bold)

#### Grotesque / Neo-Grotesque Sans (그로테스크 산세리프)  `grotesque-sans`
- maturity: mainstream
- evidence: standard
- durability: principle
- voxClass: Lineal
- description: Helvetica, Inter and Geist type. All-round for UI, body text and headlines. The dominant SaaS typeface.
- aliases: Neo-Grotesque Sans
- bestFor: All-round for UI, body text and headlines
- avoidFor: Using Inter for all text erases brand voice (ai-slop "Inter for Everything")
- fontStack: style=sans; width=proportional
- build: font-family (Inter·Geist)
- goodWith: Body Tier, Variable Fonts

#### Humanist Sans (휴머니스트 산세리프)  `humanist-sans`
- maturity: mainstream
- evidence: standard
- durability: principle
- voxClass: Lineal
- description: Sans-serifs with handwriting proportions (FF Meta, Myriad type). Highly legible thanks to a wide aperture.
- bestFor: Body text, long reading, pairs with Hangul Gothic (고딕)
- fontStack: style=sans
- styleMatch: Pairs with Hangul Gothic (고딕) Dotum (돋움)
- build: font-family (Myriad·FF Meta)
- goodWith: Gothic Hangul

#### Geometric Sans (지오메트릭 산세리프)  `geometric-sans`
- maturity: mainstream
- evidence: standard
- durability: principle
- voxClass: Lineal
- description: Sans-serifs based on geometric circle and square forms (Futura, Poppins type). For display and branding.
- bestFor: Branding, headlines
- avoidFor: Long-form body text (uniform forms reduce legibility)
- fontStack: style=sans
- build: font-family (Futura·Poppins)

## Hangul Classification

The Korean typeface branches per W3C KLREQ Appendix B. Viewed on two axes: style (form) and width (proportional and monospaced).

#### Myeongjo (Batang) (명조 (바탕))  `myeongjo`
- maturity: foundational
- evidence: standard
- durability: principle
- description: Serif Korean typefaces of calligraphic origin. Strokes have terminals, and body legibility is high.
- aliases: 바탕, 부리 계열
- bestFor: Long-form body text, print and publishing, calm tone
- avoidFor: Low-resolution small UI
- fontStack: style=myeongjo
- styleMatch: Pairs with Latin Garald types (Garamond, Sabon)
- build: font-family (Bon Myeongjo, Batang)
- goodWith: Garalde Serif

#### Gothic (Dotum) (고딕 (돋움))  `gothic-hangul`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: Sans Korean typefaces with plain, terminal-free strokes. The standard for UI and body text. Pretendard is the representative body typeface.
- aliases: 돋움, 민부리 계열
- bestFor: All-round for UI, body text and screens
- fontStack: style=gothic; width=proportional
- styleMatch: Pairs with Latin neo-humanist sans
- build: font-family (Pretendard, Dotum)
- goodWith: Humanist Sans, Body Tier

#### Handwriting (손글씨)  `son-geulssi`
- maturity: mainstream
- evidence: practice
- durability: trend
- description: Korean typefaces that look hand-written. For decoration and emotional expression.
- bestFor: Branding, emotional copy, short phrases
- avoidFor: Body text and UI (reduces legibility and neutrality)
- fontStack: style=handwriting
- build: font-family (handwriting)

#### Display Hangul (제목용 국문)  `display-hangul`
- maturity: mainstream
- evidence: practice
- durability: trend
- description: Korean typefaces dedicated to headings that show personality at large sizes. Impression takes priority over body legibility.
- bestFor: Headings, hero, posters
- avoidFor: Body text and small text
- fontStack: style=display
- build: font-family (for headings)
- goodWith: Oversized Display, Display Tier

#### Proportional vs Fixed-width Hangul (비례폭·고정폭 한글)  `proportional-fixed-hangul`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: The Hangul width distinction of KLREQ §4.1.1. A separate classification orthogonal to the Myeongjo (명조)/Gothic (고딕) form axis. Monospaced is for table and code alignment.
- bestFor: Monospaced for tables, code and number alignment; proportional for general body text
- fontStack: width=proportional | fixed
- build: font-family, font-variant-numeric: tabular-nums
- goodWith: Tabular Numbers
