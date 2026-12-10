<!-- source: vibedesignlab.net/dictionary/typography-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Typography Taxonomy, Part 1: Typography Fundamentals

The grammar of type, independent of tool or screen

## Type Anatomy

The physical structure of letterforms. It links "why is this readable at this size" to the typeface choice decision.

#### x-height (엑스하이트)  `x-height`
- maturity: foundational
- evidence: standard
- durability: principle
- description: The height of the lowercase body (excluding ascenders and descenders). A large x-height looks bigger at the same pt, so it stays readable at small sizes.
- bestFor: Large x-height typefaces suit small UI and mobile body text
- avoidFor: Combining a large x-height typeface with excessive leading makes it loose
- anatomy: axis=x-height
- build: font-family selection criterion
- goodWith: Body Tier, Counter & Aperture

#### Cap height (캡하이트)  `cap-height`
- maturity: foundational
- evidence: standard
- durability: principle
- description: The height from the baseline to the top of a capital letter. The basis for optical alignment of all-caps headings and for calculating line-height.
- bestFor: Alignment basis for all-caps labels and headings
- anatomy: axis=cap-height
- build: line-height calculation, letter-spacing
- goodWith: Label Tier

#### Counter & Aperture (카운터·어퍼처)  `counter-aperture`
- maturity: foundational
- evidence: standard
- durability: principle
- description: The closed space inside a letter (counter) and its degree of openness (aperture). Wide-aperture sans-serifs are highly legible at small sizes and low resolution.
- bestFor: Wide-aperture typefaces for captions, forms and mobile body text
- avoidFor: Narrow-aperture typefaces for small body text
- anatomy: axis=aperture
- build: font-family selection criterion
- goodWith: Body Tier

#### Stroke Contrast (획 대비)  `stroke-contrast`
- maturity: foundational
- evidence: standard
- durability: principle
- description: The difference between thick and thin strokes. High contrast (Didone) is display-only and low contrast is for body text, the branching criterion for size-based typeface selection.
- bestFor: Typeface selection branching by size
- avoidFor: High-contrast typefaces for small body text (hairlines vanish)
- anatomy: axis=stroke-contrast
- build: font-family selection, optical sizing(opsz)
- goodWith: Didone Serif, Optical Sizing
