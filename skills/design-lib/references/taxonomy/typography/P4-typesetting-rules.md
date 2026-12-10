<!-- source: vibedesignlab.net/dictionary/typography-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Typography Taxonomy, Part 4: Typesetting Rules

How to set text. Line length, leading, tracking, Hangul typesetting and micro-typography

## Measure & Leading

How many characters per line, and how much space between lines. Bringhurst's canonical figures.

#### Line Length (Measure) (줄길이 (measure))  `line-length-measure`
- maturity: foundational
- evidence: standard
- durability: principle
- description: The number of characters per line. Single column 45~75 characters (66 ideal), multi-column 40~50 characters. For Hangul, 50 characters is optimal for fast reading and 40 is the a11y upper limit (CJK = half of non-CJK).
- aliases: measure, 한 줄 글자 수
- bestFor: Body block
- avoidFor: Full-width text, dashboards
- lineLength: Latin 45-75ch (66) / Hangul 40-50 characters
- build: max-inline-size: 66ch (Latin), Width converted from CPL (Hangul), margin-inline: auto
- goodWith: ch unit, CPL

#### Leading (line-height) (행간 (leading))  `leading`
- maturity: foundational
- evidence: standard
- durability: principle
- description: The distance between baselines. On the web, unitless is recommended; body text 1.4~1.6 (Hangul 150%). The golden ratio 1.618 is only a guide; adjust by x-height and measure.
- bestFor: Body text around 1.5, headlines tighter
- avoidFor: Applying "type+2pt" or "1.5" as fixed constants (Bringhurst also treats them as variable)
- lineHeight: percent
- build: line-height: 1.5 (unitless)
- goodWith: Vertical Rhythm

#### Justified Minimum (양끝맞춤 하한)  `justified-min`
- maturity: foundational
- evidence: standard
- durability: principle
- description: Bringhurst's lower bound: when justified with fewer than 38~40 characters per line, white holes ("white acne") appear between words.
- bestFor: Secure at least 38 characters per line for justified body text
- avoidFor: justify in a narrow column (white holes)
- build: text-align: justify (only at 38ch+)
- goodWith: Hyphenation

#### Hyphenation (하이프네이션)  `hyphenation`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: The rule for splitting long words at the line end. Bringhurst: leave at least 2 characters behind and take at least 3 forward, and no more than 3 consecutive lines.
- bestFor: Justified body text, Latin text in narrow columns
- avoidFor: Hangul (syllable-based, so hyphenation is unnecessary)
- build: hyphens: auto, lang attribute
- goodWith: Justified Minimum

## Tracking & Hangul Setting

Canonical W3C KLREQ rule. The default tracking for Hangul body text is 0.

#### Tracking (letter-spacing) (자간 (tracking))  `tracking`
- maturity: foundational
- evidence: standard
- durability: principle
- description: KLREQ §7.3.1: the default tracking for Hangul, Hanja and Kana body text is 0. Negative tracking is an exception limited to display, and loose setting (넓혀짜기) is an aid to justification.
- bestFor: Body text 0 (default), display tight, justified loose
- avoidFor: Overusing negative tracking in body text (the standard is 0)
- tracking: 0 (default) | tight | loose
- build: letter-spacing: normal (body text)
- goodWith: Cap Height

#### Jangpyeong (width scaling) (장평)  `jangpyeong`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: Adjusting the horizontal width ratio of letters. Used to change the impression in headings or to fit a narrow width.
- bestFor: Adjusting heading impression, fitting width
- avoidFor: Width-scaled body text (reduces legibility)
- build: font-stretch, variable font wdth axis, transform: scaleX (avoid)
- goodWith: Variable Fonts

#### word-break: keep-all (줄바꿈 (keep-all))  `line-break-keepall`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: KLREQ §7.1: Hangul body text breaks lines by word (keep-all). The official BudouX README also recommends keep-all for Korean. auto-phrase is for Japanese, so it does not apply to Korean.
- bestFor: Korean headings and short text
- avoidFor: Long words in narrow widths (may overflow, consider releasing on small screens)
- build: :lang(ko) { word-break: keep-all }, Release at narrow widths with @media
- goodWith: Text-wrap Balance

#### Paragraph Indent (들여짜기)  `paragraph-indent`
- maturity: foundational
- evidence: standard
- durability: principle
- description: KLREQ §7.2.3: first-line indent of a paragraph (the convention is one full-width character) or hanging indent. A means of separating paragraphs.
- bestFor: Paragraph separation in print and publishing style body text
- avoidFor: Applying both paragraph margin and indent
- build: text-indent: 1em
- goodWith: Myeongjo

## Micro-typography (OpenType)

Control numerals and letters precisely with OpenType features.

#### Tabular Numbers (고정폭 숫자)  `tabular-nums`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: An OpenType feature (tnum) that makes all numeral widths equal. Essential for vertical alignment in tables, prices and data.
- bestFor: Tables, prices, dashboard figures, counters
- avoidFor: Inline numerals in body text (oldstyle looks more natural)
- openType: tabular-nums
- build: font-variant-numeric: tabular-nums
- relatedComponents: Table, DataGrid
- goodWith: Fixed-width Hangul

#### Oldstyle Numbers (올드스타일 숫자)  `oldstyle-nums`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: Numerals for body text with ascenders and descenders (onum). They blend naturally into the body flow.
- bestFor: Inline numerals in body text, editorial
- avoidFor: Figures that need tabular alignment
- openType: oldstyle-nums
- build: font-variant-numeric: oldstyle-nums
- goodWith: Garalde Serif

#### Slashed Zero (슬래시 제로)  `slashed-zero`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: A slashed zero (zero) that distinguishes 0 from O. Prevents confusion in code, serial numbers and data.
- bestFor: Code, serial numbers, data
- openType: slashed-zero
- build: font-variant-numeric: slashed-zero
- relatedComponents: CodeBlock

#### font-feature-settings (폰트 피처 설정)  `font-feature-settings`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: Low-level OpenType feature control such as ligatures, small caps and stylistic sets. Prefer the standard font-variant-* properties where possible.
- bestFor: Enabling typeface-specific features (ligatures, small caps)
- avoidFor: Handling with low-level control what the standard font-variant-* can do
- build: font-feature-settings, font-variant-* (preferred)

## Line Wrapping

CSS refines line break positions to improve aesthetics and legibility.

#### text-wrap: balance (균형 줄바꿈)  `text-wrap-balance`
- maturity: emerging
- evidence: standard
- durability: principle
- description: Distributes heading lines to equal widths. Binary-searches the minimum width that does not increase the line count. Beyond 6 lines in Chromium or 10 lines in Firefox, it falls back to normal wrap.
- bestFor: Headings, card titles, CTAs, short text
- avoidFor: Long body text (performance), bounded containers such as cards (uneven right margin)
- textWrap: balance
- build: text-wrap: balance, @supports guard
- relatedComponents: Heading
- goodWith: Headline Tier

#### text-wrap: pretty (고아단어 방지)  `text-wrap-pretty`
- maturity: emerging
- evidence: standard
- durability: principle
- description: Adjusts the last few lines of body text to prevent orphan words. A slow algorithm that refines only the ending, not a full rebalance.
- bestFor: Blog body text, articles, long text
- avoidFor: When expecting a full line rebalance
- textWrap: pretty
- build: text-wrap: pretty, @supports guard
- relatedComponents: Paragraph
- goodWith: Body Tier
