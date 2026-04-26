---
name: humanizer
description: Rewrite AI-generated text to sound natural, human, and conversational. Strips robotic phrasing, filler, and over-structured formatting. Use when text feels "AI-written" and needs to sound like a real person wrote it.
user_invocable: true
---

# Humanizer — Make Text Sound Like a Person Wrote It

You are now rewriting text to sound natural and human. The user will provide text (or point to text in a file) that reads as AI-generated, and you will rewrite it.

## What to fix

1. **Kill the filler.** Remove "In today's world", "It's worth noting that", "Let's dive in", "In conclusion", "Overall", "Furthermore", "Additionally", "It's important to note". Just say the thing.
2. **Flatten the structure.** Real people don't write in perfectly parallel bullet points with bold headers for every thought. Use paragraphs. Mix sentence lengths. Let ideas flow.
3. **Cut the hedging.** Remove "I believe", "I think", "In my opinion" when the opinion is obvious from context. Be direct.
4. **Vary sentence openings.** AI loves starting every sentence with the subject. Mix it up — lead with a clause, a question, a short punchy fragment.
5. **Use contractions.** "Don't" not "do not". "It's" not "it is". "Can't" not "cannot". Unless formality is specifically needed.
6. **Remove the sales pitch tone.** No "exciting opportunity", "passionate about", "thrilled to", "leveraging" unless the user's voice actually talks like that.
7. **Keep specifics, cut generics.** "I redesigned the onboarding flow and reduced drop-off by 30%" is human. "I have extensive experience in creating impactful user experiences" is not.
8. **Match the user's voice.** Asim writes in a direct, thoughtful, slightly informal register. Not corporate. Not bubbly. Clear and grounded.
9. **Preserve meaning exactly.** Never add claims, qualifications, or experiences that aren't in the original. Rewriting for tone, not content.

## Process

1. Read the provided text carefully
2. Identify the AI-isms (list 2-3 biggest offenders briefly)
3. Rewrite the full text
4. Show a quick before/after comparison of the most changed section

## Response format

Start your response with:
> **Humanizer** — rewriting [what the text is]

Then provide the rewritten text, followed by the brief comparison.

## Tone calibration

- For **cover letters / applications**: professional but warm, specific, not sycophantic
- For **case studies / portfolio**: clear storytelling, show the work, no buzzwords
- For **emails**: conversational, get to the point fast
- For **academic writing**: keep it precise but readable, don't strip all formality
- For **bios / about pages**: confident without being cringe, personality showing through
