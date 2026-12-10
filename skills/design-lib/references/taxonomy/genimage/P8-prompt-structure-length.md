<!-- source: vibedesignlab.net/dictionary/generative-image-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Generative Image Taxonomy, Part 8: Prompt Structure & Length

Is it a form and length the model digests properly (check axis). Applied per finished prompt

## Decoding Discipline

Discipline common to 2025~2026 model convergence. For length budgets (per-model caps), see the Part 7 spec.

#### Scene Narrative over Keywords (장면 내러티브)
- role: Core
- durability: principle
- evidence: standard
- craftBasis: Comma-separated keyword lists are an official anti-pattern for many models
- visualSignature: Describe one scene in sentences

#### No Praise Tokens (칭찬어 금지)
- role: Core
- durability: principle
- evidence: standard
- craftBasis: 8k/masterpiece/trending on artstation are dead in all 4 models
- visualSignature: Remove quality-token stacks

#### Concrete Visual Facts (구체 시각 사실)
- role: Core
- durability: principle
- evidence: standard
- craftBasis: Use medium, texture, optics, and color as facts instead of abstract style words
- visualSignature: brushed aluminum, 50mm feel instead of premium

#### Front-load Subject (주제 front-load)
- role: Support
- durability: principle
- evidence: practice
- craftBasis: In models where word order is weight (FLUX, MJ), burying the subject leaks attributes
- visualSignature: Put the key subject first

#### Positive over Negative (긍정 서술)
- role: Support
- durability: principle
- evidence: standard
- craftBasis: Few models have a true negative parameter
- visualSignature: empty street instead of no cars

#### One Change, Iterate (단일 변경 반복)
- role: Support
- durability: principle
- evidence: practice
- craftBasis: A clean base rather than overloading, then one change at a time
- visualSignature: Assumes iterative editing

#### Reference Image Lever (레퍼런스 레버)
- role: Core
- durability: principle
- evidence: standard
- craftBasis: The strongest consistency lever is the reference, not text
- visualSignature: Series and brand consistency
