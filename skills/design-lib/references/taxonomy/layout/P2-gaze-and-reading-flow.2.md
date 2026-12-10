<!-- source: vibedesignlab.net/dictionary/layout-taxonomy v0.4, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Layout Taxonomy, Part 2: Gaze and Reading Flow

The paths and priorities along which the user's eyes scan the screen

## Entry Points & Emphasis

A device that designs the point the gaze reaches first and the point where it stops.

#### Dominant Entry Point (지배적 진입점)  `dominant-entry-point`
- maturity: foundational
- evidence: standard
- description: Unlike the situation where several equal entry candidates scatter the gaze, this is a device that places a single starting point on the screen that overwhelms all other elements, so the gaze is forced to reach it first. It concentrates size and contrast on one element and draws the gaze to the key message or CTA on a single-purpose landing page.
- bestFor: Single-purpose landing pages, clear CTA guidance
- avoidFor: Screens that present several equal choices
- build: CSS Grid, Flexbox
- goodWith: Focal Point, Centered Hero
- reflow: Reorder
- relatedComponents: Oversized Display, Heading, Button

#### Visual Anchor (시각 앵커)  `visual-anchor`
- maturity: mainstream
- evidence: practice
- description: Unlike the situation where all elements scatter with similar weight, this is a device in which one strong visual element, such as a large image or illustration, holds the gaze and acts as an anchor to dwell on. Surrounding text is placed subordinate to this anchor so that the gaze pools in one place in the hero area instead of scattering.
- bestFor: Hero images, key illustrations
- build: CSS Grid, object-fit:cover
- relatedComponents: Image, Oversized Display
- goodWith: Full-bleed Hero
- reflow: Stack
- avoidFor: Screens where several elements are equally important and a single anchor distorts the hierarchy

#### Scan Stoppers (스캔 정지점)  `scan-stoppers`
- maturity: mainstream
- evidence: practice
- description: Unlike the flow of scrolling quickly past a long page, this is a device that inserts a band of strong color, whitespace or size contrast between body sections to force the gaze to stop while scrolling. Place a mid-page CTA or key metric at this stopping point, but use it sparingly, because if it is too frequent everything is emphasized and the effect disappears.
- bestFor: Mid-page CTA on long pages, emphasis banners
- build: Flexbox, background-color, padding
- relatedComponents: Alert, Button, Statistic
- goodWith: CTA Banner, Stat / Metric Band
- reflow: Stack
- avoidFor: Screens where contrast elements are so frequent that everything is emphasized and emphasis disappears

#### Above-the-fold Priority (첫 화면 우선순위)  `above-the-fold-priority`
- maturity: mainstream
- evidence: standard
- description: Unlike the assumption that the needed information is somewhere and users will scroll, this is a principle that gathers the headline, key visual and CTA within one screen above the fold, on the premise that many users leave after seeing only the first screen before scrolling. It sets information priority by first-screen height on conversion-focused landing pages.
- aliases: Above the Fold, 폴드 위
- bestFor: Conversion-focused landing pages, delivering the key message
- promptExample: Place headline, CTA and key visual within the first screen
- build: CSS Grid, min-height:100vh
- goodWith: Hero-Centric Landing
- reflow: Stack
- avoidFor: Short single screens where the fold concept is weak, or comparison screens where all information must be spread out at once
- relatedComponents: Oversized Display, Heading, Button

#### Progressive Disclosure Layout (점진적 공개 배치)  `progressive-disclosure`
- maturity: mainstream
- evidence: standard
- description: Unlike the assumption that every option must be spread out on one screen, this is an information layout that exposes only as much as the current step needs and folds the rest or defers it to the next step to lower cognitive load (NN/g). It splits complex forms and onboarding into steps, but is not used for screens meant for at-a-glance comparison.
- aliases: Progressive Disclosure, 점진적 노출
- bestFor: Complex forms, onboarding, settings screens
- avoidFor: Screens where all information must be compared at a glance
- build: Collapse / Accordion, Steps, details/summary
- relatedComponents: Collapse / Accordion, Steps, Tabs
- goodWith: Scroll-triggered Reveal
- reflow: Stack
