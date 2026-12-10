<!-- source: vibedesignlab.net/dictionary/typography-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Typography Taxonomy, Part 5: Responsive & Fluid Behavior

How does type change with the viewport and container?

## Fluid & Variable

Size and form change continuously with the viewport and font axes.

#### Fluid Typography (clamp) (유동 타이포 (clamp))  `fluid-clamp`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: Continuously adjusts size without breakpoints via clamp(min, vw+rem, max). For large or emphasized text, and unsuitable for body text (the range is only a few px).
- bestFor: Large text such as Display and Headline
- avoidFor: Body text (small range), pure vw (ignores zoom)
- fluidScale: clamp(min_rem, calc(rem+vw), max_rem)
- a11yFloor: Mixing in rem is required, body text >=1rem
- build: font-size: clamp(1rem, calc(0.8rem + 1vw), 1.5rem)
- printAssumption: Binding to vw makes it responsive
- webCorrection: vw alone ignores 200% zoom and fails WCAG 1.4.4. Mix rem into clamp to support zoom
- goodWith: Display Tier, rem

#### Variable Fonts (가변 폰트)  `variable-fonts`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: A font that holds axes such as weight, width and opsz in one file. Treats weight as a continuous range, not discrete values. Browser support since 2018.
- bestFor: Multiple weights, responsive, kinetic, file savings
- avoidFor: When only a single weight is needed (overinvestment)
- variableAxes: wght | wdth | opsz
- build: font-variation-settings, font-weight (standard property where possible), font-optical-sizing
- goodWith: Weight Contrast, Optical Sizing

#### Optical Sizing (opsz) (광학 사이징 (opsz))  `optical-sizing`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: A variable axis that adjusts the letterform to size. Small letters get heavier strokes and a larger x-height; large letters get delicate, high-contrast forms. Enabled by default if the font has the axis.
- bestFor: When using one typeface broadly from body text to display
- opticalSize: opsz auto
- variableAxes: opsz
- build: font-optical-sizing: auto, font-variation-settings: "opsz"
- goodWith: Stroke Contrast, Variable Fonts

## Container Responsive

Responds to the parent container size, not the viewport.

#### Container Query Units (cqi) (컨테이너 쿼리 단위)  `container-query-units`
- maturity: emerging
- evidence: standard
- durability: principle
- description: 1% of the container inline size (cqi). Component-level responsive typography for cards, sidebars, dashboards, etc. Browser support since 2023.
- bestFor: Component-level responsive for cards, sidebars, etc.
- avoidFor: When the container queries itself
- containerUnit: cqi
- build: container-type: inline-size, font-size: clamp(1rem, 5cqi, 2rem)
- goodWith: Fluid Typography (clamp)

## Font Loading & CLS

The font loading strategy determines visibility and layout shift.

#### font-display (폰트 디스플레이)  `font-display`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: Render strategy during font loading. swap (FOUT) = body text visibility, optional = performance first, block (FOIT) = icon fonts only.
- bestFor: swap = body text, optional = performance first, block = icon fonts
- avoidFor: block for body text (worsens LCP)
- fontLoading: swap | optional | block
- build: @font-face { font-display: swap }
- goodWith: Fallback Metrics (CLS)

#### FOUT / FOIT (폰트 깜빡임)  `fout-foit`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: Flash of unstyled text (FOUT, swap) / flash of invisible text (FOIT, block). Phenomena that result from the loading strategy.
- bestFor: Understand the trade-offs when choosing a loading strategy
- build: Result of the font-display choice
- goodWith: font-display, Fallback Metrics (CLS)

#### Fallback Metrics (CLS) (폴백 메트릭 정합)  `fallback-metrics`
- maturity: emerging
- evidence: standard
- durability: principle
- description: Match fallback font metrics to the web font with size-adjust and ascent-override to eliminate layout shift (CLS).
- bestFor: Eliminating CLS when swapping web fonts
- fontLoading: size-adjust | ascent-override
- build: @font-face { size-adjust; ascent-override }
- relatedComponents: Paragraph
- goodWith: font-display
