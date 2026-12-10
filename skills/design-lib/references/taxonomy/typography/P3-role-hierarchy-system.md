<!-- source: vibedesignlab.net/dictionary/typography-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Typography Taxonomy, Part 3: Role & Hierarchy System

What is this text's role? The recommended spine that M3 and KRDS converged on

## Role Tiers

Role-based tiers of Display/Headline/Title/Body/Label. Each tier has pc and mobile size, weight and line-height tokens.

#### Display (디스플레이)  `display-tier`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: The largest text on screen. For brand statements and hero. Per KRDS Display Large: pc 60px / mobile 44px, weight 700, line-height 150%.
- bestFor: Hero, brand message, text-only landing
- avoidFor: Information-dense screens
- sizePc: 57~60px
- sizeMobile: 44~45px
- lineHeight: percent
- weight: 700
- fluidScale: clamp() target
- build: font-size: clamp(), text-wrap: balance
- relatedComponents: Display, Hero
- goodWith: Oversized Display, Fluid Typography

#### Headline (헤드라인)  `headline-tier`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: Section and page titles. Emphasized text smaller than Display but larger than body text.
- bestFor: Section titles, page headings
- sizePc: 32~45px
- sizeMobile: 24~28px
- lineHeight: percent
- fluidScale: clamp() target
- build: semantic h1-h2, font-size: clamp(), text-wrap: balance
- relatedComponents: Heading
- goodWith: Text-wrap Balance

#### Title (타이틀)  `title-tier`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: Small titles for cards and blocks. One step of emphasis above body text.
- bestFor: Card titles, list headers, form sections
- sizePc: 20~24px
- sizeMobile: 18~20px
- lineHeight: percent
- build: semantic h3-h4, font-weight
- relatedComponents: Card, ListItem

#### Body (본문)  `body-tier`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: Body text for reading. The Hangul base (Pretendard GOV) renders optically small, so KRDS recommends 17px for body text. Line-height 150%.
- bestFor: Paragraphs, descriptions, reading content
- sizePc: 16~17px
- sizeMobile: 15~16px
- lineHeight: percent
- lineLength: Latin 66ch / Hangul 50 characters
- a11yFloor: >=1rem(16px)
- build: font-size: 1.0625rem(17px), line-height: 1.5, max-inline-size
- relatedComponents: Paragraph
- goodWith: Line Length (Measure), Text-wrap Pretty

#### Label (라벨)  `label-tier`
- maturity: mainstream
- evidence: standard
- durability: principle
- description: Short text of UI elements such as buttons, tags and captions. The smallest role tier.
- bestFor: Buttons, tags, captions, form labels
- avoidFor: Using the text.disabled token for secondary body text (low contrast)
- sizePc: 12~14px
- sizeMobile: 12~13px
- lineHeight: percent
- build: font-size, font-weight (medium)
- relatedComponents: Button, Chip, Caption
