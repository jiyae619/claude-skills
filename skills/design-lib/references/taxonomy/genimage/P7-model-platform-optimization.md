<!-- source: vibedesignlab.net/dictionary/generative-image-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Generative Image Taxonomy, Part 7: Model & Platform Optimization

Which generator to carry this intent to and how (model-specific, baseline late 2025 to 2026-06)

## Backend Profiles

Per-generator prompt form, length, parameters, negatives, and consistency levers. Durability = model-specific (pinned to version).

#### Nano Banana (Gemini) (나노 바나나)
- role: Core
- durability: model-specific
- evidence: standard
- craftBasis: Descriptive prose (slots [Subject][Action][Location][Composition][Style]), direct it like a cinematographer
- visualSignature: Respects cinema vocabulary individually, best-in-class text legibility, 2K/4K
- spec: length=60-120 words; aspect=image_config.aspect_ratio; size=1K/2K/4K (uppercase K); negative=None; seed=None; reference=≤14
- pitfalls: Praise-word stacks backfire, film stock brand names unconfirmed (description recommended)

#### GPT-image (OpenAI) (GPT-image)
- role: Core
- durability: model-specific
- evidence: standard
- craftBasis: Description + explicit labeled constraints (background→subject→details→constraints)
- visualSignature: Instruction following, best-in-class text rendering, face preservation
- spec: length=32k characters allowed, base + iteration; quality=low/med/high; moderation=auto/low; negative=None; seed=None; reference=Edits ≤16, input_fidelity:high
- pitfalls: Loosely interprets camera specs, yellow cast, strong moderation

#### fal.ai (FLUX/Recraft/Ideogram/SeeDream) (fal.ai 호스팅)
- role: Core
- durability: model-specific
- evidence: standard
- craftBasis: FLUX natural-language prose (early tokens strong), Recraft structured (style enum), Ideogram sectioned, SeeDream clause stacks
- visualSignature: FLUX photoreal, strongest literal camera control
- spec: length=FLUX ~40~50 words (512 tokens); params=guidance_scale/steps(open), raw(FLUX ultra), style/colors/style_codes; negative=FLUX none / Ideogram has it; seed=Yes (FLUX/Ideogram/SeeDream)
- pitfalls: Token weights (w:1.3)/++/[] are ignored by FLUX and SeeDream, overwritten by Ideogram MagicPrompt
- modelSupport: FLUX is faithful to film stock names and named bodies

#### Midjourney (미드저니)
- role: Core
- durability: model-specific
- evidence: practice
- craftBasis: Short photo brief (front = weight), no public API (Discord)
- visualSignature: Best default aesthetics in the industry, strongly responsive to lighting and film stock names
- spec: length=30-80 tokens; params=--ar, --s (photoreal 0~100), --raw, --sref, --oref, --no, {permutations}; negative=--no(=-0.5); seed=Weak
- pitfalls: Praise-word stacks backfire in V7, real person names banned, weak precision control
