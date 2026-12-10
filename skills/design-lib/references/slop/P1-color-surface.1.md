<!-- source: vibedesignlab.net/dictionary/ai-slop-taxonomy v0.1, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# AI Slop Taxonomy, Part 1: Color · Surface

The AI signatures that show first in color, gradients and materials

## Gradient & Color

A cliche of covering the screen in a particular color or gradient so it looks finished.

#### Purple-Blue Gradient (보라-파랑 그라디언트)  `purple-blue-gradient`
- detect: kind=code; signals=linear-gradient(?=[^)]*(#7c3aed|#8b5cf6|#a855f7))(?=[^)]*(#3b82f6|#6366f1|#2563eb)), from-(purple|violet|indigo)-; note=The shadcn/v0 family defaults to neutral zinc, so for raw Tailwind and unstyled generated output this is the strongest signal. Lineage: Tailwind UI bg-indigo-500 (acknowledged by its creator, unquantified; Adam Wathan's 2025-08 apology tweet)
- description: A gradient flowing from purple to blue repeats across hero backgrounds, CTAs, orbs and text.
- tell: It covers surfaces with a gradient, without thinking about composition or Hierarchy, to imitate an "innovative" impression.
- whyDisliked: A fossil of the 2015-2020 modern web, it reads as instantly dated and bland. It has hardened into the unofficial flag of AI demos.
- severity: strong
- cause: median
- aliases: AI Purple, VibeCode Purple
- escape: Monochromatic (design), 60% Dominant (design)
- source: prg.sh, r/webdev

#### Indigo-500 Accent (인디고 액센트)  `indigo-accent`
- detect: kind=code; signals=#6366f1|#4f46e5|#818cf8, bg-indigo-[45]00; note=Not a signal if the brand deliberately adopted indigo. Flag only when it is hardcoded outside the project palette
- description: Buttons, links and focus states are all painted in one lavender-indigo tone (like #6366f1).
- tell: A single accent leaked after the Tailwind UI default bg-indigo-500 contaminated the training data.
- whyDisliked: There is no sign that a brand color was chosen, giving the impression that "no color was decided."
- severity: weak
- cause: median
- aliases: bg-indigo-500
- escape: 10% Accent (design), Complementary (design)
- source: adamwathan (X), prg.sh

#### Everywhere Glow (도처의 컬러 글로우)  `everywhere-glow`
- detect: kind=hybrid; signals=0 0 [2-9][0-9]px, drop-shadow; note=When a colored Glow of 20px+ repeats across many elements. A single focal Glow is legitimate. Purposeless Glow paired with dark mode is a confirmed 2026 pattern (Fountain Institute)
- description: Large colored Glow, neon outer glow and soft box-shadow sit behind every element.
- tell: It covers everything uniformly with Glow instead of building depth, so the light has no intent.
- whyDisliked: Every element glows equally, so Hierarchy disappears and the eyes tire.
- severity: weak
- cause: no-constraint
- escape: Figure-Ground (layout), Z-axis Layering (layout)
- source: developersdigest

#### Iridescent Computational Palette (무지갯빛 계산적 팔레트)  `iridescent-palette`
- detect: kind=hybrid; signals=#22d3ee|#67e8f9|#a78bfa|#f472b6; note=Flag for dark background + simultaneous high-saturation cyan, pink and purple. Whether a Hierarchy (dominant/accent) exists needs judgment
- description: Cyan and neon accents on dark, with rainbow and metallic color relationships, build a "hyperreal" surface.
- tell: The color relationships look computed rather than drawn from traditional color harmony, so they feel artificial.
- whyDisliked: Unrelated to the real brand and content context, it reads as cold and empty.
- severity: weak
- cause: median
- escape: Analogous (design), Split-Complementary (design)
- source: developersdigest, UX Planet

#### Mesh/Aurora Background Default (메시·오로라 배경 디폴트)  `mesh-aurora-background`
- detect: kind=hybrid; signals=radial-gradient[^;]{0,120}radial-gradient, blur-3xl; note=Evidence downgraded (v0.3): the only tell rejected as a keyword artifact in the self-adversarial verification of the 3.2M Reddit corpus study. Never judge on its own; handle only in combination with everywhere-glow
- description: A flowing aurora or Mesh Gradient of blurred color blobs is used as every hero background.
- tell: The background is flashy regardless of content, so it reads as "filling an empty screen."
- whyDisliked: The same background repeats across countless AI sites, so personality drops to zero.
- severity: weak
- cause: no-constraint
- escape: Negative Space (layout), Swiss / Editorial (design)
- source: 925studios

#### Saturated Multicolor Palette (풀채도 다색 팔레트)  `saturated-multicolor-palette`
- detect: kind=hybrid; signals=#00d9ff|#ff006e|#39ff14|#ccff00; note=Flag when 3 or more high-saturation accent hues are used at once. Judging the absence of Hierarchy is up to a human (Fountain Institute 2026, 3-0 verified)
- description: Several high-saturation colors such as electric blue, hot pink and acid green are laid on one screen at once, with no dominant/accent Hierarchy.
- tell: There are many colors, but none has a role. An echo of gaming and crypto training data.
- whyDisliked: The eye cannot decide where to go, and there is no sign that a brand color was chosen.
- severity: weak
- cause: median
- escape: 60% Dominant (design), 10% Accent (design)
- source: thefountaininstitute.com

#### Floating Gradient Orb (떠다니는 그라디언트 오브)  `floating-gradient-orb`
- detect: kind=hybrid; signals=radial-gradient, filter: *blur; note=A blurry round purple-blue orb behind the hero. A candidate when a blurred radial gradient floats as background decoration. Exclude deliberate brand backgrounds.
- description: A blurry round purple-blue gradient orb floats behind the hero section.
- tell: It scatters blur orbs to fill the empty background and pretend to be "designed." It fills space with decoration, not composition.
- whyDisliked: As a twin signal of the purple-blue gradient, it reads at a glance as AI-generated.
- severity: weak
- cause: median
- aliases: blurred orb, violet orb
- escapeNote: Remove the background decoration and build Hierarchy with Negative Space, or fill the hero with real content (product screenshot, typography).
- source: deep-research 2026-07 (floating violet gradient orbs behind hero)

#### Cream + Serif + Sage Default (크림·세리프·세이지 기본값)  `tasteful-default-cream-serif`
- detect: kind=judgment; note=An emerging 2026 pattern. The combination of cream/beige background + serif headline + sage green (or amber) accent has hardened into a "tasteful default" and repeats. A reaction against the purple gradient. Exclude when it is a real brand intent.
- description: Having avoided purple, cream background + serif title + sage green repeats as the new bland default.
- tell: The choice to "not look like AI" has itself become another default. Post-purple converges into the new cliche.
- whyDisliked: It looks like personality, but many 2026 outputs converge on the same palette, so it is just another average.
- severity: weak
- cause: median
- aliases: tasteful default, sage green trend, amber-cream accent
- escapeNote: Derive the palette from content and brand grounds. Do not reflexively use a trending combination; decide contrast and roles first.
- source: deep-research 2026-07 (cream+serif+sage tasteful default)

#### Safe Green Regression (세이프 그린 회귀)  `safe-green-regression`
- detect: kind=hybrid; signals=#10b981|#059669|#34d399, emerald-[45]00|text-emerald|bg-emerald; note=If purple/indigo is banned in the prompt, the model reverts to the default emerald green (Safe Green). Exclude if the brand deliberately adopted green. A candidate only when emerald dominates outside the project palette.
- description: The model, now barred from purple, reverts to a single emerald green tone and paints buttons and accents with it.
- tell: Blocking one default only moves it to the next default; there is still no sign that a color was decided.
- whyDisliked: It is green instead of purple, but the structure of "no color chosen" is unchanged.
- severity: weak
- cause: median
- aliases: emerald default, safe green
- escapeNote: Do not give only a ban list; actively specify the palette from brand grounds. Distribute colors by role (dominant/secondary/accent).
- source: deep-research 2026-07 (emerald Safe Green regression after indigo ban)
