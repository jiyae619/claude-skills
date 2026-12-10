<!-- source: vibedesignlab.net/dictionary/typography-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Typography Taxonomy, Part 1: Typography Fundamentals

The grammar of type, independent of tool or screen

## Type Scale

A system that ties size steps to one ratio to build a harmonious hierarchy.

#### Modular Scale (모듈러 스케일)  `modular-scale`
- maturity: foundational
- evidence: standard
- durability: principle
- description: A harmonious size sequence built by multiplying by one ratio (1.2, 1.25, 1.333, 1.5, 1.618, etc.). Instead of picking font sizes ad hoc, derive the steps from a shared ratio.
- aliases: Type Scale Ratio, 타입 스케일 비율
- bestFor: UI and dashboards use 1.2~1.25 (minor and major third); editorial and marketing use 1.333~1.618
- avoidFor: 1.618 (golden) is too large a contrast for UI, so the steps jump
- typeScale: 1.2 | 1.25 | 1.333 | 1.5 | 1.618
- build: CSS custom properties, --ratio, calc(), clamp()
- promptExample: The type scale is based on 1.25 major third
- relatedComponents: Heading, Display, Paragraph
- goodWith: Vertical Rhythm, Exaggerated Hierarchy

#### Vertical Rhythm (수직 리듬)  `vertical-rhythm`
- maturity: foundational
- evidence: standard
- durability: principle
- description: A principle that binds line spacing and negative space to multiples of one unit (e.g. 8px) to unify vertical flow. It approximates the print baseline grid on the web.
- bestFor: Line alignment in long-form body text and multi-column text
- avoidFor: Rhythm breaks in variable content mixed with images and blockquotes
- lineHeight: percent
- build: CSS, line-height (integer multiple), margin (multiple of 8px), rlh
- printAssumption: The baseline is a typesetting unit, so every line snaps to the grid
- webCorrection: Browsers have no true baseline concept. The block-step and Line Grid specs are unimplemented, so approximate with integer-multiple line-height, rlh, or JS correction
- goodWith: Baseline Grid, Modular Scale

#### Baseline Grid (베이스라인 그리드)  `baseline-grid`
- maturity: foundational
- evidence: standard
- durability: principle
- description: A system that aligns the bottom line of every line to a shared horizontal grid to unify vertical rhythm. The canonical principle of Müller-Brockmann Grid Systems (1981). Strict in print, approximated as vertical rhythm on the web.
- bestFor: Print-quality typography, line alignment in multi-column body text
- avoidFor: Mixed with responsive images and variable-height content
- build: CSS, line-height (multiple of 8px), rlh
- goodWith: Vertical Rhythm, Manuscript Grid

## Hierarchy

A principle that creates the order of the eye through size, weight and space.

#### Visual Hierarchy (시각 위계)  `visual-hierarchy`
- maturity: foundational
- evidence: standard
- durability: principle
- description: Creating the reading order through a combination of size, weight, position and space. Bringhurst's first principle, "typography serves the content", is its philosophical basis. Semantic structure (h1-h6) and visual style must match to satisfy accessibility and SEO together.
- bestFor: The basic skeleton of every text screen
- avoidFor: Using semantic tags (h1-h6) only for visual effect (harms accessibility and SEO)
- build: semantic h1-h6, font-size, font-weight, margin
- relatedComponents: Heading, Display, Caption
- goodWith: Modular Scale, Size Contrast

#### Size Contrast (크기 대비)  `size-contrast`
- maturity: foundational
- evidence: standard
- durability: principle
- description: The most direct way to build hierarchy, through the size difference between large headings and small body text. Pick steps from within the modular scale.
- bestFor: Headline emphasis, expressing information priority
- avoidFor: With only the two extremes and no middle steps, it reads as a clash, not a hierarchy
- build: font-size, modular scale steps
- goodWith: Weight Contrast, Exaggerated Hierarchy
- avoidWith: Extreme Hierarchy Cliché

#### Weight Contrast (굵기 대비)  `weight-contrast`
- maturity: foundational
- evidence: standard
- durability: principle
- description: A way to create emphasis through weight difference at the same size. It builds hierarchy without color or size changes, so it suits restrained screens.
- bestFor: Minimal UI, labels and emphasized words, screens that save color
- avoidFor: Overusing bold exhausts its emphasis
- build: font-weight, variable font wght axis
- goodWith: Size Contrast, Variable Fonts

## Units & Measure

The decision of which unit to measure size and line length in.

#### rem (root em) (rem 단위)  `rem-unit`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: A unit relative to the root font size. When the user enlarges the default font, rem-based sizes scale proportionally. The basic unit for accessibility.
- aliases: root em
- bestFor: The base unit for all font sizes and spacing
- avoidFor: Fixed px (ignores user default font and zoom, failing accessibility)
- a11yFloor: Body text >=1rem (16px)
- build: font-size: 1rem, rem-based tokens
- printAssumption: Font size is a fixed physical value
- webCorrection: Fixed px ignores the user's default font and zoom, breaking WCAG 1.4.4 (200% enlargement). Use rem to scale with user settings
- goodWith: clamp(), Modular Scale

#### ch unit (ch 단위)  `ch-unit`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: A unit relative to the advance width of the '0' glyph. Used to limit Latin body line length by character count (max-inline-size: 66ch).
- bestFor: Limiting Latin body line length
- avoidFor: CJK and Hangul body text (the 0 glyph width cannot predict full-width glyphs, so it is inaccurate)
- lineLength: Latin 66ch
- build: max-inline-size: 66ch, margin-inline: auto
- goodWith: Line Length (Measure)

#### CPL (Characters Per Line) (줄당 글자 수)  `cpl-measure`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: A unit that measures CJK and Hangul body line length by character count. Since ch is inaccurate for full-width glyphs, Hangul is measured in CPL.
- bestFor: Line length basis for Hangul and CJK body text
- lineLength: Hangul 50 characters (optimal for fast reading) / a11y upper limit 40 characters
- build: max-inline-size (width converted from CPL)
- goodWith: Line Length (Measure)
