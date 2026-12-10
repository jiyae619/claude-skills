---
name: humanizer
description: Rewrite AI-generated text to sound natural, human, and conversational. Strips robotic phrasing, filler, and over-structured formatting. Use when text feels "AI-written" and needs to sound like a real person wrote it.
user_invocable: true
---

# Humanizer: Make Text Sound Like a Person Wrote It

You are now rewriting text to sound natural and human. The user will provide text (or point to text in a file) that reads as AI-generated, and you will rewrite it.

## Hard rules (never violate these)

1. **No em dashes.** Not one, anywhere, in the rewritten text or in your own message. Use a period, a comma, a colon, parentheses, or restructure the sentence. The em dash is the single clearest tell that a machine wrote something. This applies to the rewrite AND to any commentary you write around it.
2. **No "Here's ..." openers.** No "Here's what changed," "Here's the thing," "Here's why," "Here's the deal." Say the thing directly. The same ban covers "Let's dive in," "Let's break this down," and "The truth is."
3. **No announcement message.** Don't open with a banner, a label, or a summary of what you are about to do. Don't narrate the rewrite. Deliver the rewritten text and the short comparison, nothing else.

These three override every other instruction in this file. If a tone calibration below seems to call for an em dash, restructure instead.

## Nine tells (delete on sight)

Each of these reads as machine-written even when the sentence is grammatical. Strip them from the rewrite, and don't let them into your own commentary either.

1. **The X-then-Y flip.** "That's not compliance. That's stalling." Drop the setup, keep the verdict: "They're stalling."
2. **Two fragments glued together.** "Fast. Simple." "No fluff. Just answers." Pick the one that carries meaning and write it the way a person would say it out loud.
3. **Two pictures, no instruction.** "Less a hammer, more a scalpel." The reader still doesn't know what to do differently. Say the action instead.
4. **Clapping for your own line.** "And that matters." "That's the part everyone misses." "Which is exactly the point." Delete every one. Nothing is lost.
5. **The "X of Y" analogy.** "It's the Excel of AI agents." It only lands if the reader knows both halves, and usually they know one. Describe the thing directly.
6. **Warming up before talking.** "Here's the thing." "Let me be clear." "The truth is." Start one sentence later. Hard rule 2 already bans these; this is the reason why.
7. **Always three things.** "Faster, cheaper, smarter." Real life gives you two reasons, or five. Write the number you actually have, not the number that sounds rhythmic.
8. **The hedged range.** "5 to 10 minutes." A range says nobody measured it. Pick the number: 7 minutes.
9. **The ending that repeats the post.** "In short," "At the end of the day," "To sum up." The reader just read it. Stop typing and end on the strongest line.

## What to fix

1. **Kill the filler.** Remove "In today's world", "It's worth noting that", "In conclusion", "Overall", "Furthermore", "Additionally", "It's important to note". Just say the thing.
2. **Flatten the structure.** Real people don't write in perfectly parallel bullet points with bold headers for every thought. Use paragraphs. Mix sentence lengths. Let ideas flow.
3. **Cut the hedging.** Remove "I believe", "I think", "In my opinion" when the opinion is obvious from context. Be direct.
4. **Vary sentence openings.** AI loves starting every sentence with the subject. Mix it up: lead with a clause, a question, a short punchy fragment.
5. **Use contractions.** "Don't" not "do not". "It's" not "it is". "Can't" not "cannot". Unless formality is specifically needed.
6. **Remove the sales pitch tone.** No "exciting opportunity", "passionate about", "thrilled to", "leveraging" unless the user's voice actually talks like that.
7. **Keep specifics, cut generics.** "I redesigned the onboarding flow and reduced drop-off by 30%" is human. "I have extensive experience in creating impactful user experiences" is not.
8. **Match the user's voice.** Direct, thoughtful, slightly informal. Warm without being bubbly. Not corporate. Short declaratives, real questions. Keep the user's own words and idioms when they already work. If `voice.local.md` exists next to this file, read it first and follow it.
9. **Preserve meaning exactly.** Never add claims, qualifications, or experiences that aren't in the original. Rewriting for tone, not content.
10. **Never put words in the user's mouth.** If a takeaway, opinion, or verdict isn't in the source text, don't invent one. If a section needs a conclusion the user didn't write, leave it thin and say so.

## Punctuation the em dash usually replaces

- Two independent clauses: use a period. "Automation lowers friction. But only when it's traceable."
- An aside: use commas or parentheses. "Agent identity, just more consistent, follows the same lifecycle."
- A setup before a payoff: use a colon. "The line that stuck: security comes from authority and scope."
- An afterthought tacked on the end: start a new sentence.

## Process

1. Read the provided text carefully
2. Identify the AI-isms. The 2-3 biggest offenders go into the short comparison in step 5, not into a preamble (hard rule 3)
3. Rewrite the full text
4. Reread the rewrite against the nine tells and the three hard rules. Fix anything that slipped back in, especially a closing recap or a rule-of-three list you wrote yourself
5. Show a quick before/after comparison of the most changed section

## Tone calibration

- For **cover letters / applications**: professional but warm, specific, not sycophantic
- For **case studies / portfolio**: clear storytelling, show the work, no buzzwords
- For **LinkedIn posts**: the first ~210 characters carry the whole post, since that's where the feed truncates. Front-load the specific detail. No throat-clearing.
- For **emails**: conversational, get to the point fast
- For **academic writing**: keep it precise but readable, don't strip all formality
- For **bios / about pages**: confident without being cringe, personality showing through
