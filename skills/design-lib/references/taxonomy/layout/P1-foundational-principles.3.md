<!-- source: vibedesignlab.net/dictionary/layout-taxonomy v0.4, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Layout Taxonomy, Part 1: Foundational Principles

The grammar of layout that applies regardless of tool or screen

## Visual Hierarchy

A priority device that decides what is seen first. It designs the order of the gaze.

#### Scale Contrast (크기 대비)  `scale-contrast`
- maturity: foundational
- evidence: standard
- description: The strongest hierarchy signal, which decides what is seen first through size difference between elements. Keeping headings and body at similar sizes creates no gaze order, but widening the size gap makes the larger one read first. It is used for hero headlines and emphasizing key metrics.
- bestFor: Hero headlines, emphasizing key metrics
- build: clamp(), font-size scale
- goodWith: Dominant Entry Point, Modular Scale
- reflow: Stack
- avoidFor: Uniform lists where every item must read as equal
- relatedComponents: Oversized Display, Heading, Statistic

#### Weight Contrast (굵기 대비)  `weight-contrast`
- maturity: foundational
- evidence: standard
- description: A hierarchy that creates strong and weak emphasis within the same size through differences in font weight and density. Setting all text at one weight reads flat, but a bold heading and regular body establish hierarchy. It is used to distinguish headings from body and to emphasize labels.
- bestFor: Heading/body distinction, label emphasis
- build: font-weight, opacity
- goodWith: Scale Contrast
- reflow: Stack
- avoidFor: Single font-weight screens with only one weight step
- relatedComponents: Heading, Paragraph, Label

#### Spatial Grouping (공간 그룹핑)  `spatial-grouping`
- maturity: foundational
- evidence: standard
- description: A layout that shows relationships through the proximity (Gestalt) principle, that elements placed close together read as one group. Spreading all items at equal spacing hides the groups, but tight spacing inside groups and wide spacing between them reveals the structure. It is used to group form fields and organize information inside cards.
- aliases: Proximity, 근접성
- bestFor: Form field groups, information groups inside cards
- build: Flexbox, gap, Differential margin
- goodWith: Macro/Micro Whitespace
- reflow: Stack
- avoidFor: A single grid that spreads all elements at equal spacing
- relatedComponents: Form, List, Descriptions

#### Figure-Ground (형상-배경)  `figure-ground`
- maturity: foundational
- evidence: standard
- description: A contrast that separates foreground from background through lightness and layers to lift the object of attention. Laid flat on the same plane, it is unclear what is on top, but laying down a dark background and raising the object makes the foreground stand out. It is used for modals, Overlay Hero and emphasis cards.
- bestFor: Modals, Overlay Hero, emphasis cards
- build: z-index, backdrop overlay, box-shadow
- goodWith: Overlay Hero, Z-axis Layering
- reflow: Stack
- avoidFor: Tables and lists that must read flat, with no foreground/background distinction
- relatedComponents: Modal / Dialog, Spotlight, FullBleed

#### Focal Point (초점)  `focal-point`
- maturity: foundational
- evidence: standard
- description: A single element that dominates the screen so the eye reaches it first. Lining up several equal buttons and links scatters the gaze, but making just one large and strong gathers the gaze there. It is used for single-CTA screens and the first screen of a landing page.
- bestFor: Single-CTA screens, first screen of a landing page
- build: Size and color contrast, Whitespace isolation, z-index
- goodWith: Dominant Entry Point, Rule of Thirds
- reflow: Stack
- avoidFor: Menu and option screens that list several equal choices
- relatedComponents: Button, Hero + Scroll, Spotlight

#### Z-axis Layering (레이어드(깊이))  `z-axis-layering`
- maturity: mainstream
- evidence: standard
- description: A layout that overlaps elements and adds shadows to create a depth hierarchy along the front-back (z-axis) of the screen. Placing everything on the same plane looks flat, but raising cards and laying shadows shows what floats above. It is used for overlapping compositions, card elevation and a three-dimensional impression.
- bestFor: Overlapping compositions, card elevation, three-dimensional impression
- build: z-index, box-shadow, transform
- goodWith: Overlap/Off-grid, Figure-Ground
- avoidWith: Swiss / International Grid
- reflow: Stack
- avoidFor: Swiss / International Grid, where strict flat alignment without overlap is the rule
- relatedComponents: StackedCard, OverlappingStack, HoverCard
