<!-- source: vibedesignlab.net/dictionary/ai-slop-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# AI Slop Taxonomy, Part 8: Meta · Root Causes

The structural causes that produce individual cliches. The starting point for remedies

## Root Causes

The mechanism that produces surface cliches. One item explains signals from several Parts at once.

#### Mean-Best Aesthetic (평균의 평균 미감)  `mean-best-aesthetic`
- detect: kind=judgment; note=Homogenization has been progressing since before AI (CHI 2021: layout distance down 30%+ since 2007, correlation 0.77 with library reuse). LLMs accelerate it by replacing deliberate choice with probabilistic defaults (arXiv 2603.13036)
- description: Without constraints, the LLM outputs the median of its training corpus and converges on "blandness."
- tell: The umbrella concept from which all surface cliches ultimately derive.
- whyDisliked: Design is the sum of decisions, but only an average with the decisions missing remains.
- severity: strong
- cause: median
- aliases: mean best, median aesthetic
- escape: Asymmetric Balance (layout)
- source: r/vibecoding, prg.sh

#### Vague Taste-Word Prompting (취향 단어만 던지기)  `vague-taste-word-prompting`
- detect: kind=judgment; note=Shown empirically to be incurable by prompting alone (CHBAH 2025: even with creativity prompts, parameters and CoT, collective diversity stays below half that of humans). Concrete specification and human intervention are the only remedy
- description: It gives only taste words like "modern, clean, premium" and no concrete specification.
- tell: With no specification, the model fills in with defaults.
- whyDisliked: Intent is not conveyed, so the result falls to the same average every time.
- severity: strong
- cause: underspec
- source: illustration.app

#### No Brand Constraint (제약 부재)  `no-brand-constraint`
- detect: kind=judgment; note=As of 2025, generative tools cannot apply a design system reliably (NN/g). Check whether token and guardrail documents exist
- description: It generates fast, with no brand tokens, accessibility criteria or content guardrails.
- tell: Signs of uncritically applied trend patterns are spread across the whole screen.
- whyDisliked: With no grounds for differentiation, it cannot be told apart from competing screens.
- severity: strong
- cause: no-constraint
- source: developersdigest, illustration.app

#### Differentiation Failure (차별화 실패)  `differentiation-failure`
- detect: kind=judgment; note=Judge whether you can point to differentiating elements against competitors and references
- description: A homogenized state where the result cannot be told apart from other contemporary AI outputs.
- tell: "I feel like I've seen this" becomes the first reaction.
- whyDisliked: Brand assets do not accumulate and nothing is memorable.
- severity: strong
- cause: median
- aliases: homogenization, 동질화
- escape: Anti-AI Humantouch Type (design)
- source: Forbes, AXE-WEB

#### No Pre-Implementation Verification (구현 전·후 검증 부재)  `no-pre-implementation-verification`
- detect: kind=judgment; note=Check whether a pre-implementation specification and post-implementation review process exists
- description: Humans do not review the generated result, so slop fonts, broken Hierarchy and dead links remain.
- tell: The cause that the Korean community points to as the center of gravity of the diagnosis.
- whyDisliked: Defects ship as is and cement a sloppy impression.
- severity: strong
- cause: no-verify
- escape: Aspect-ratio Discipline (layout)
- source: Threads(KR), Instagram(KR)

#### Cargo Cult of 2020 Web (2020 웹의 화석화)  `cargo-cult-2020-web`
- detect: kind=judgment; note=Judge uncritical imitation of 2015-2020 trend elements (gradients, glass, oversized radius)
- description: It mistakes 2018-2022 trend patterns for the current "modern" and reproduces them.
- tell: The aesthetic is frozen at the time of the training data, so it feels as if time has stopped.
- whyDisliked: As a trend that has already passed, it gives a dated, behind-the-times impression.
- severity: weak
- cause: median
- escape: Swiss / Editorial (design)
- source: prg.sh, community
