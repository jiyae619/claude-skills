<!-- source: vibedesignlab.net/dictionary/design-taxonomy v0.5, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Design Taxonomy, Part 2: Interactive patterns

Patterns that define dynamic behavior and effects

## KineticTypography (Effects applied to the text itself)

Patterns that give text itself a dynamic effect. Work with typography alone, without depending on other visual elements

#### CharacterStagger
- description: Sequential animation by character/word/line
- dependency: GSAP SplitText / Framer Motion
- frequency: High

#### TextScramble
- description: Random characters → final text decoding effect
- dependency: GSAP ScrambleTextPlugin
- frequency: High

#### Typewriter
- description: Typing one character at a time + blinking cursor
- dependency: CSS / GSAP
- frequency: High

#### BlurInReveal
- description: Blurry → sharp focus reveal
- dependency: Framer Motion / GSAP
- frequency: High

#### LettersPullUp
- description: Vertical reveal through a mask
- dependency: GSAP SplitText
- frequency: High

#### GlitchText
- description: RGB Split, digital glitch effect
- dependency: Pure CSS
- frequency: Medium

#### FlipWords
- description: Word rotation/cycling animation
- dependency: Framer Motion / GSAP
- frequency: High

#### AnimatedGradientText
- description: Text gradient color cycling
- dependency: Pure CSS
- frequency: Medium

## Scroll (Element effects driven by scroll position)

Patterns that apply effects to individual elements based on scroll position

#### Parallax
- description: Depth created by moving background/foreground at multiple speeds
- dependency: GSAP ScrollTrigger
- frequency: High

#### ScrollReveal
- description: Fade/slide reveal on viewport entry
- dependency: GSAP ScrollTrigger / IO API
- frequency: High

#### ScrollScrubbing
- description: Animation progress = linked to scroll position
- dependency: GSAP ScrollTrigger scrub
- frequency: High

#### ImageSequence
- description: Image frame playback driven by scroll
- dependency: GSAP + Canvas
- frequency: Medium

#### SmoothScroll
- description: Inertia-based smooth scrolling
- dependency: Lenis
- frequency: High

#### ScrollProgress
- description: Page reading progress indicator
- dependency: CSS / GSAP
- frequency: Medium

#### ScrollSnap
- description: Automatic alignment to section boundaries
- dependency: Pure CSS
- frequency: Medium

#### Scroll3DEffect
- description: Scroll-linked 3D rotation/movement
- dependency: GSAP + CSS 3D
- frequency: Medium

## ContentTransition (Connecting context between sections)

Patterns that connect the context before and after sections and create continuity in the content flow

#### StickyStacking
- description: Cards stacking like a deck
- dependency: CSS sticky + GSAP
- frequency: High

#### HorizontalScroll
- description: Vertical scroll → horizontal movement conversion
- dependency: GSAP ScrollTrigger pin
- frequency: High

#### PinnedContentSwap
- description: Pinned section + only the inner content transitions
- dependency: GSAP ScrollTrigger
- frequency: High

#### SectionWipe
- description: Section reveal with clip-path
- dependency: GSAP + clip-path
- frequency: Medium

#### ViewTransition
- description: Browser-native page/state transition
- dependency: View Transitions API
- frequency: Medium

#### ZoomTransition
- description: Scroll-linked zoom in/out transition
- dependency: GSAP ScrollTrigger
- frequency: Medium

#### BlockRevealWipe
- description: Solid-color block slides, then content is revealed
- dependency: CSS / GSAP
- frequency: Medium

## Motion (Motion for storytelling and staging)

Patterns that visualize layout or content state changes for storytelling/staging purposes

#### FadeTransition
- description: Basic opacity transition (enter/exit/crossfade)
- dependency: CSS / Framer Motion
- frequency: High

#### LayoutAnimation
- description: Smooth transition of position/size changes of the same element
- dependency: Framer Motion layout
- frequency: High

#### StaggeredReveal
- description: Staggered sequential animation of elements
- dependency: Framer Motion / GSAP
- frequency: High

#### AnimatePresence
- description: Exit animation (before DOM removal)
- dependency: Framer Motion
- frequency: High

#### SharedLayoutAnimation
- description: Morphing transition between different elements
- dependency: Framer Motion layoutId
- frequency: High

#### FLIPGridAnimation
- description: Grid item position movement on filter/sort
- dependency: GSAP Flip / Framer Motion
- frequency: High

#### SpringPhysics
- description: Spring-physics-based bounce/overshoot
- dependency: Framer Motion / GSAP
- frequency: High

#### Marquee
- description: Infinite Loop horizontal flow (text/image/card)
- dependency: CSS / GSAP
- frequency: High

#### SVGMorphing
- description: Shape transformation between SVG paths
- dependency: GSAP MorphSVG / Flubber
- frequency: Medium

#### LottieAnimation
- description: After Effects-based vector animation
- dependency: lottie-web
- frequency: Medium

## DynamicColor (Dynamic color change)

Patterns that handle dynamic color changes

#### AuroraBackground
- description: Flow of color blobs with Blur applied
- dependency: Pure CSS
- frequency: High

#### CursorReactiveGradient
- description: Cursor-position-reactive gradient/Glow
- dependency: JS + CSS variables
- frequency: High

#### AnimatedTextGradient
- description: Text gradient color cycling
- dependency: Pure CSS
- frequency: High

#### GrainyGradient
- description: Noise Texture overlay gradient
- dependency: SVG filter + CSS
- frequency: Medium

#### DarkModeTransition
- description: Expand/wipe animation on theme switch
- dependency: View Transitions API
- frequency: Medium

#### Spotlight
- description: Spotlight effect focused on a specific area
- dependency: CSS radial-gradient
- frequency: Medium

#### MeshGradient
- description: WebGL-based organic multicolor flow
- dependency: Three.js / Gradient.js
- frequency: Medium

#### AmbientBackground
- description: Subtle continuous movement of particles/blobs
- dependency: CSS / Canvas
- frequency: Medium
