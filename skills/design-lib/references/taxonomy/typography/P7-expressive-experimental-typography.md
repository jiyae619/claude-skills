<!-- source: vibedesignlab.net/dictionary/typography-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Typography Taxonomy, Part 7: Expressive & Experimental Typography

What attitude to apply. Itemizes only definable expression mechanisms

## Expressive Type

Intentionally transforms legibility norms for attention and identity. Do not apply in body text areas.

#### Kinetic Typography (키네틱 타이포그래피)  `kinetic-typography`
- maturity: emerging
- evidence: practice
- durability: trend
- description: Moving text. Brownie's temporal typography (motion: scrolling, dynamic layout / fluid) is the academic classification. The barrier to entry dropped as GSAP became free.
- bestFor: Hero, interactive branding, scroll storytelling
- avoidFor: Users with vestibular disorders or motion sensitivity, body text legibility areas
- build: @media (prefers-reduced-motion: reduce) reset, matchMedia, @keyframes | Web Animations API | GSAP
- a11yFloor: Distinguish WCAG 2.3.3 (interaction motion) / 2.2.2 (autoplay); prefers-reduced-motion is required
- relatedComponents: Hero, Display
- goodWith: Variable Fonts, Oversized Display

#### Oversized Display (오버사이즈 디스플레이)  `oversized-display`
- maturity: mainstream
- evidence: practice
- durability: trend
- description: Large headlines of 48~120px+. Text replaces the hero image. Linked to the opsz axis and fluid clamp.
- bestFor: Hero, brand statement, text-only landing
- avoidFor: Body text, information-dense screens
- fluidScale: Large clamp() upper limit
- build: font-size: clamp(), text-wrap: balance, optical sizing
- relatedComponents: Display
- goodWith: Display Tier, Fluid Typography (clamp)

#### Brutalist Typography (브루탈리스트 타이포)  `brutalist-typography`
- maturity: emerging
- evidence: practice
- durability: trend
- description: Raw, rough type, system fonts, high contrast, 0px geometry. Differentiates through intentional anti-polish (subject of the UMich Dialectic peer-reviewed analysis).
- bestFor: Landing pages with strong art direction, campaigns, differentiation
- avoidFor: Body text, forms, navigation, pages where accessibility is essential
- build: system-ui font, border-radius: 0, font-weight contrast
- goodWith: Anti-design Typography
- avoidWith: Body Tier

#### Anti-design Typography (안티디자인 타이포)  `anti-design-typography`
- maturity: experimental
- evidence: practice
- durability: trend
- description: Type that stages intentional immaturity and imperfection. Where brutalism is rough authenticity, this is "feigned immaturity", so the intent differs.
- bestFor: Indie brands, fashion, counterculture tone
- avoidFor: Products where trust and clarity matter, body text
- build: Irregular letter-spacing, transform: rotate, Intentional misalign
- goodWith: Brutalist Typography
- avoidWith: Body Tier

## Deconstruction

Intentionally subverts hierarchy, legibility and the grid, trading them for emotion and attention. Collides head-on with web accessibility (WCAG 1.4.x).

#### Deconstructed / Experimental Type (해체 타이포)  `deconstructed-type`
- maturity: experimental
- evidence: practice
- durability: trend
- description: Intentionally destroys hierarchy, alignment and legibility. The lineage runs Weingart to Cranbrook (McCoy) to Carson/Emigre. It trades legibility for emotion and attention.
- bestFor: Landing pages with strong art direction, exhibitions, posters, one-off campaigns
- avoidFor: Body text, UI, pages where accessibility is essential, multilingual
- build: position: absolute, Negative letter-spacing/margin, transform: rotate, z-index layer
- avoidWith: Body Tier, Line Length (Measure)

#### Overlapping / Layered Type (중첩 레이어 타이포)  `overlapping-layered`
- maturity: experimental
- evidence: practice
- durability: trend
- description: Overlaps text with images or other text to create depth. For hero and covers.
- bestFor: Hero, covers, artwork
- avoidFor: When securing the contrast ratio (WCAG 1.4.3) is difficult
- build: mix-blend-mode, z-index, position
- goodWith: Deconstructed / Experimental Type

#### Reverse / Disrupted Reading (역방향·비선형 읽기)  `reverse-disrupted-reading`
- maturity: experimental
- evidence: practice
- durability: trend
- description: Scatters the reading order in reverse or non-linear fashion. Risks a mismatch between visual order and DOM order.
- bestFor: Print and static artwork
- avoidFor: Every screen that needs a logical screen reader order
- build: Visual order != DOM order (risk)
- avoidWith: Body Tier
