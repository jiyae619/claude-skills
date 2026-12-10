<!-- source: vibedesignlab.net/dictionary/ai-slop-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# AI Slop Taxonomy, Part 6: Copy · UX Writing

Signs of AI writing shown in phrasing, punctuation and formatting

## Phrasing & Punctuation

A cliche of overusing stock phrases, formulaic constructions and particular punctuation marks.

#### Em-Dash Overuse (em-dash 남발)  `em-dash-overuse`
- detect: kind=code; signals=—; note=Era-sensitive: reports say OpenAI eased this in its late-2025 models. This project has a no-em-dash rule, so flag even 1 instance
- description: Three or four em-dashes per paragraph connect elaborations and transitions.
- tell: Academic and journal corpora were weighted heavily as high quality in training, so the model overuses it.
- whyDisliked: Humans mix punctuation unconsciously, while AI leans on a single mark.
- severity: weak
- cause: median
- escape: Caption (design)
- source: Rolling Stone, Wikipedia

#### AI Buzzword Stack (AI 상투어 더미)  `ai-buzzword-stack`
- detect: kind=code; signals=unleash|elevate|seamless|robust|cutting-edge|delve|harness|empower, 혁신적|시너지|잠재력을 극대화|여정을 시작; note=Vocabulary tells rotate by model generation (2023-mid24: delve·tapestry·testament / mid24-mid25: align with·fostering·showcasing / persistent core: crucial·pivotal·vibrant·underscore). The list must be updated per era (Wikipedia Signs of AI writing, COLING 2025)
- escapeNote: Replace abstract nouns (innovation, synergy, journey) with one sentence about what the product actually does.
- description: It stacks unleash, elevate, seamless, robust, cutting-edge, delve and harness to give only an impression.
- tell: Stock phrases with no specificity repeat in every sentence.
- whyDisliked: You never find out what the product does.
- severity: strong
- cause: median
- source: Content Beta, Wikipedia

#### Vague Aspirational Headline (막연한 포부형 헤드라인)  `vague-aspirational-headline`
- detect: kind=judgment; note=Judge the absence of measurable facts on what, for whom, and with what result
- escapeNote: Rewrite the headline with measurable facts on what, for whom, and with what result.
- description: A meaningless phrase averaging headlines of the "Build the future of work" type.
- tell: A default of throwing out only a grand vision with no concrete value.
- whyDisliked: It fits any product, so it cannot be identified or remembered.
- severity: strong
- cause: median
- source: 925studios

#### Rule of Three Everywhere (3의 법칙 남용)  `rule-of-three-everywhere`
- detect: kind=hybrid; signals=하게. [가-힣]+하게. , ,\s[a-z]+,\sand\s[a-z]+; note=Only the three-comma frame is regex-detectable; telling adjectives apart needs judgment. Use only as a weighted flag, never a binary verdict
- escapeNote: Use a group of three only when it reflects the real structure; otherwise cut it down to one concrete sentence.
- description: Three adjectives and three short phrases repeat in every section, disguising itself as thorough.
- tell: Groups of 3 repeat mechanically, regardless of content density.
- whyDisliked: The rhythm is monotonous and reads as habit, not intent.
- severity: weak
- cause: median
- source: Wikipedia, Olivia Cal

#### Not Just X but Y (대조 구문 반복)  `not-just-x-but-y`
- detect: kind=code; signals=[Nn]ot just [^,.]+,\sbut, 뿐만 아니라|단순한 [^,.]{1,20}가 아니라
- escapeNote: Drop the "not X but Y" contrast frame and describe the substance of Y directly.
- description: Balanced contrast sentences of the "It is not just A, it is B" type repeat.
- tell: A formulaic rhetorical structure that imitates depth.
- whyDisliked: The same frame repeats and reads as empty flourish.
- severity: weak
- cause: median
- source: Wikipedia, Olivia Cal

#### Bold-Header Colon Lists (볼드 헤더 콜론 리스트)  `bold-header-colon-lists`
- detect: kind=code; signals=[*][*][^*]+[*][*]:, <strong>[^<]+</strong>:
- escapeNote: Instead of a bold noun + colon list, connect with sentences that carry facts.
- description: Each bullet uses a bold header + colon + explanation format, with key terms bolded excessively.
- tell: The AI answer format leaks straight into user-facing copy.
- whyDisliked: It reads as written by a summarizer, not a speaker.
- severity: weak
- cause: median
- source: Wikipedia

#### Emoji Overuse (이모지 남발)  `emoji-overuse`
- detect: kind=hybrid; signals=[🚀✨💯🎉🔥]; note=Flag at 2 or more per paragraph
- escapeNote: Use at most 1 emoji per paragraph when it adds meaning; remove decorative ones.
- description: Green checks and repeated smileys are inserted excessively into body text and bullets.
- tell: A default format of patching emphasis with emoji.
- whyDisliked: It undermines seriousness and is visually distracting.
- severity: weak
- cause: no-constraint
- source: developersdigest, Olivia Cal

#### Hedging Language (책임 회피 어법)  `hedging-language`
- detect: kind=hybrid; signals=아마도|일반적으로|대부분의 경우|수 있습니다|것으로 보입니다; note=Distinguish from legitimate hedging such as legal notices
- escapeNote: Replace liability-evading adverbs (maybe, generally, "can be ~") with grounded assertions.
- description: A phrasing that avoids affirmation, like "may help" or "can potentially," runs throughout.
- tell: The model's safety tone lingers even in marketing copy.
- whyDisliked: It reads like an unconfident product and loses persuasiveness.
- severity: weak
- cause: median
- source: Olivia Cal

#### Korean AI Translationese (한국어 AI 번역투)  `korean-ai-translationese`
- detect: kind=hybrid; signals=당신의|그것은|에 있어|게임 체인저; note=Candidate detection only. Final judgment and polishing belong to the humanize-korean family
- escapeNote: Rewrite literal translations of English constructs (당신의 [your], ~에 있어 [in terms of ~], 그것은 [it is]) with Korean word order and subject omission.
- description: Translationese Korean from English: "오늘날 빠르게 변화하는" [in today's fast-changing], inanimate subjects, excessive passives and parallelism.
- tell: English corpus patterns carry over into Korean and become awkward translationese.
- whyDisliked: Korean readers instantly spot it as "machine-written."
- severity: strong
- cause: median
- aliases: 번역투, AI 티
- source: humanize-korean (내부)
