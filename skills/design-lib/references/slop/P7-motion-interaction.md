<!-- source: vibedesignlab.net/dictionary/ai-slop-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# AI Slop Taxonomy, Part 7: Motion · Interaction

Signs of purposeless movement and unrefined interaction

## Motion Defaults

A cliche of motion and microinteractions that are applied or omitted without meaning.

#### Generic Fade-In on Scroll (천편일률 페이드인)  `generic-fade-in`
- detect: kind=code; signals=whileInView|useInView|data-aos|ScrollReveal; note=When the same fade-in repeats across all sections. A one-off use is legitimate
- description: Every scroll-reveal animation is handled as a fade-up with the same timing and easing.
- tell: The same effect is applied across all elements regardless of state and context.
- whyDisliked: The motion conveys no information and repeats purely as decoration.
- severity: weak
- cause: median
- escape: StaggeredReveal (design), ScrollReveal (design)
- source: developersdigest

#### Motion Without Meaning (의미 없는 모션)  `motion-without-meaning`
- detect: kind=judgment; note=Judge whether motion conveys state and causality or is decoration
- description: It adds purposeless movement such as bouncing buttons, wiggling icons and floating badges.
- tell: It overuses motion on the default assumption that "moving is good."
- whyDisliked: It distracts attention and causes fatigue.
- severity: weak
- cause: no-constraint
- escape: LayoutAnimation (design)
- source: developersdigest

#### Missing Micro-Interactions (마이크로 인터랙션 부재)  `missing-micro-interactions`
- detect: kind=hybrid; signals=:hover; note=Approximated by the rate of missing hover/focus styles relative to interactive elements. The signal is for confirming existence; the absence is the tell
- description: State transitions are empty, like a hover that does nothing and a click with no feedback.
- tell: A sign that the default template was not refined.
- whyDisliked: With no response, the screen feels dead.
- severity: weak
- cause: no-verify
- escape: HoverCard (design), SpringPhysics (design)
- source: The Fountain Institute

#### Parallax & Marquee Overuse (패럴랙스·마키 남용)  `parallax-marquee-overuse`
- detect: kind=code; signals=parallax|marquee|Marquee
- description: Parallax backgrounds and endlessly flowing logo marquees are inserted as defaults with no context.
- tell: It uncritically clones the parts of a "trendy site."
- whyDisliked: It cuts performance, and effects take precedence over content.
- severity: weak
- cause: no-constraint
- escape: Parallax (design), Marquee (design)
- source: community
