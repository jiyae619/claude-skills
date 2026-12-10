<!-- source: vibedesignlab.net/dictionary/ai-slop-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# AI Slop Taxonomy, Part 2: Typography

Signs of "never chosen" in font selection and pairing

## Typeface Defaults

A cliche of converging on safe sans-serifs and repeated pairings.

#### Inter for Everything (Inter 도배)  `inter-for-everything`
- detect: kind=code; signals=fontFamily[^;}]{0,60}(Inter|Geist|Space Grotesk|Instrument Serif)|family=(Inter|Geist)|font-(inter|geist); note=The candidate font list is era-sensitive (as of 2026, Instrument Serif is the latest reflex). Exclude deliberate brand adoption; only when it is a single stack with no role separation
- description: A safe sans-serif such as Inter, Geist or Poppins is used for all text.
- tell: As the most common fonts in training data, they reveal that no deliberate typeface choice was made.
- whyDisliked: The brand voice disappears and all sites look like siblings.
- severity: weak
- cause: median
- escape: High-Contrast Serif (design), Variable Fonts (design), Anti-AI Humantouch Type (design)
- source: developersdigest, 925studios

#### Italic Serif Accent Word (이탤릭 세리프 강조어)  `italic-serif-accent`
- detect: kind=hybrid; signals=fontStyle[^,}]{0,20}italic; note=A pattern of switching only one word of a headline to serif italic. Distinguish from quotation and bibliographic conventions
- description: In an all-Inter hero, only one word is set in italic serif, or a large italic serif is used as the main headline.
- tell: A single pattern that rose in 2025-2026 as the "universal AI startup hero."
- whyDisliked: A device aimed at differentiation has paradoxically become the most common signal.
- severity: strong
- cause: median
- escape: Scale Contrast (layout), Weight Contrast (layout)
- source: developersdigest, Figma trends

#### Repeated Font Combos (반복 폰트 조합)  `repeated-font-combos`
- detect: kind=judgment; note=Check whether the loaded font combination (like Inter+Playfair) matches a reference combination
- description: Combinations like Space Grotesk + Instrument Serif + Geist reappear on page after page.
- tell: A particular "trendy" combination is cloned demo after demo, so the sources look the same.
- whyDisliked: It gives the impression that the font pairing was borrowed, not done by hand.
- severity: weak
- cause: median
- escape: Neo-Grotesque Sans (design)
- source: developersdigest

#### All-Caps Eyebrow / Title Case (대문자 라벨·타이틀케이스)  `all-caps-eyebrow`
- detect: kind=hybrid; signals=textTransform[^,}]{0,20}uppercase, uppercase tracking-; note=Uppercase overlaps with human practice (AP style), so standalone false positives are high. Promote when combined with the hero pill badge and expanded tracking
- description: Section Labels are set in small uppercase letter-spacing, and headings capitalize the first letter of every word.
- tell: It copies the SaaS template's default Hierarchy signal as is.
- whyDisliked: It breaks the reading rhythm and forces a formulaic marketing tone.
- severity: weak
- cause: median
- escape: Weight Contrast (layout)
- source: developersdigest

#### Monospace Body Aesthetic (모노스페이스 본문 미감)  `monospace-body-aesthetic`
- detect: kind=hybrid; signals=font-family:[^;]*mono, font-mono|Geist Mono|JetBrains Mono; note=Monospace is laid across body and UI to aim for a "developer-like" impression. The 2026 cousin of Inter for Everything. Exclude legitimate mono in code blocks and terminal UI; a candidate only when mono dominates body/headline.
- description: It sets non-code body, headlines and UI entirely in monospace to imitate a "tech" mood.
- tell: In trying to avoid purple/Inter, a monospace like Geist Mono has become the new reflex default.
- whyDisliked: Long-form readability drops, and the "developer vibe" itself has hardened into another homogeneous cliche.
- severity: weak
- cause: median
- aliases: Geist Mono everything, developer aesthetic
- escapeNote: Use monospace by role, only for code, figures and Labels. Choose a readable proportional typeface for body on content grounds.
- source: deep-research 2026-07 (monospace body regression)

## Type Effects

Indiscriminate application of decorative effects to text.

#### Gradient Text (그라디언트 텍스트)  `gradient-text`
- detect: kind=code; signals=WebkitBackgroundClip[^,}]{0,20}text|background-clip: *text|bg-clip-text
- description: A purple-blue gradient color is applied to headlines and keywords.
- tell: A default of patching with a color gradient when there is no other means of emphasis.
- whyDisliked: It harms contrast and readability and extends the color cliche into text.
- severity: weak
- cause: no-constraint
- escape: Scale Contrast (layout)
- source: developersdigest

#### Extreme Hierarchy Cliché (극단 위계 클리셰)  `extreme-hierarchy-cliche`
- detect: kind=hybrid; signals=font-size: *(9[6-9]|1[0-9][0-9])px; note=When a 96px+ Display is juxtaposed with 12px Labels and the middle tier is missing
- description: Only 120px+ headlines and 10-12px micro text are juxtaposed, with no middle steps.
- tell: Aiming only for drama, it throws sizes to the two extremes with no Modular Scale.
- whyDisliked: The mid-level information disappears, so it reads as collision, not Hierarchy.
- severity: weak
- cause: underspec
- escape: Modular Scale (layout)
- source: community
