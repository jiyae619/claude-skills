<!-- source: vibedesignlab.net/dictionary/design-taxonomy v0.5, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# Design Taxonomy, Part 1: Basic components

Static UI building blocks

## Typography (Text expression and decoration)

Patterns for the semantic expression and visual decoration of text

#### Heading
- description: Heading hierarchy (h1-h6)
- source: 공통

#### Paragraph
- description: Body text
- source: 공통

#### Label
- description: Form/UI element Label
- source: 공통

#### Link
- description: Text link
- source: 공통

#### Caption
- description: Supporting description text
- source: 공통

#### Blockquote
- description: Quotation
- source: Shadcn, Ant

#### Code
- description: Code block/inline
- source: Shadcn

#### Kbd
- description: Keyboard shortcut display
- source: Shadcn

#### List
- description: Ordered/unordered list
- source: 공통

## Container (Basic unit of visual boundaries and grouping)

The basic unit of visual boundary that holds other elements. Serves a structural role with no independent meaning

#### Box
- description: Basic wrapper container
- source: 공통

#### Separator / Divider
- description: Divider
- source: Shadcn, MD3, Ant

#### Collapse / Accordion
- description: Collapsible container
- source: Shadcn, Ant

#### ScrollArea
- description: Scrollable area
- source: Shadcn

#### AspectRatio
- description: Fixed-ratio container
- source: Shadcn

#### Space
- description: Spacing-control container
- source: Ant

## Card (Standard pattern for self-contained units of information)

A pattern for grouping self-contained information units. Can convey meaning on its own

### Basic components

#### BaseCard
- description: Basic Card structure
- source: 공통

#### ElevatedCard
- description: Shadow-emphasis Card
- source: MD3

#### OutlinedCard
- description: Border-emphasis Card
- source: MD3

#### FilledCard
- description: Background-color-emphasis Card
- source: MD3

#### MediaCard
- description: Card with media
- source: 공통

#### ActionCard
- description: Card with action button
- source: Ant

### Structural extensions

#### BentoCard
- description: Variable-size Card for Bento Grid
- source: Common

#### TallCard
- description: 9:16 vertical (optimized for mobile/social)
- source: Common

#### StackedCard
- description: Layered Card deck
- source: Unusual

#### SwipeableCard
- description: Tinder-style swipe Card
- source: Common

#### ExpandingCard
- description: Card that expands on click
- source: Common

#### FramelessCard
- description: Borderless content Card
- source: Unusual

#### SplitCard
- description: Internally split Card
- source: Common

## Media (Displaying and managing images, video and audio)

Display and interaction management of media content

### Basic components

#### Image
- description: Image display (lazy load, fallback)
- source: Ant

#### Avatar
- description: Profile image
- source: Shadcn, Ant

#### Carousel
- description: Media slider
- source: Shadcn, MD3, Ant

#### Gallery
- description: Image gallery/grid
- source: -

#### Lightbox
- description: Fullscreen media viewer
- source: -

#### QRCode
- description: QR code generation
- source: Ant

### Extensions

#### VideoBackground
- description: Section background video
- source: Common

#### 3DObjectEmbed
- description: 3D model embed
- source: Unusual

## Data Display (Visualization of structured data)

Patterns for showing repetitive/comparative data

#### Table
- description: Data table
- source: Shadcn, Ant

#### DataTable
- description: Table with sort/filter/pagination
- source: Shadcn

#### List
- description: Data list
- source: MD3, Ant

#### Tree
- description: Tree structure
- source: Ant

#### Timeline
- description: Chronological events
- source: Ant

#### Statistic
- description: Statistic value display
- source: Ant

#### Descriptions
- description: Key-value description list
- source: Ant

#### Badge
- description: Status/count display
- source: Shadcn, MD3, Ant

#### Tag
- description: Label/category display
- source: Ant

#### Progress
- description: Progress display
- source: Shadcn, MD3, Ant

#### Calendar
- description: Calendar/date display
- source: Ant

#### Empty
- description: Empty state display
- source: Shadcn, Ant

#### Skeleton
- description: Loading skeleton
- source: Shadcn, Ant

## In-page Navigation (Navigating content within a page)

Patterns that link to other content within the same page. Moves within the page without a page/route transition

#### Tabs
- description: Tab switching
- source: Shadcn, MD3, Ant

#### Anchor
- description: Table of contents/anchor links
- source: Ant

#### Steps
- description: Step indicator
- source: Ant

#### Pagination
- description: Pagination
- source: Shadcn, Ant

#### Breadcrumb
- description: Breadcrumb
- source: Shadcn, Ant

#### SegmentedControl
- description: Segment selection
- source: MD3

## Input & Control (Collecting and manipulating user input)

Patterns for receiving values from the user

#### Button
- description: Basic button
- source: 공통

#### IconButton
- description: Icon button
- source: MD3

#### FAB
- description: Floating action button
- source: MD3, Ant

#### Input
- description: Text input
- source: 공통

#### Textarea
- description: Multiline input
- source: 공통

#### Select
- description: Dropdown select
- source: 공통

#### Combobox
- description: Searchable select
- source: Shadcn

#### Checkbox
- description: Checkbox
- source: 공통

#### Radio
- description: Radio button
- source: 공통

#### Switch
- description: Toggle switch
- source: 공통

#### Slider
- description: Slider
- source: 공통

#### DatePicker
- description: Date picker
- source: Shadcn, MD3, Ant

#### TimePicker
- description: Time picker
- source: MD3, Ant

#### ColorPicker
- description: Color picker
- source: Ant

#### Upload
- description: File upload
- source: Ant

#### InputOTP
- description: OTP input
- source: Shadcn

#### InputNumber
- description: Number input
- source: Ant

#### Rate
- description: Star rating input
- source: Ant

#### Transfer
- description: Item transfer select
- source: Ant

#### Cascader
- description: Hierarchical select
- source: Ant

#### Mentions
- description: @mention input
- source: Ant

#### AutoComplete
- description: Autocomplete
- source: Ant

#### Form
- description: Form wrapper/validation
- source: Shadcn, Ant

#### Chip
- description: Select/filter/input chips
- source: MD3

## Layout (Spatial arrangement and structure)

Patterns that determine the position of other elements

### Basic components

#### Grid
- description: Grid Systems
- source: Ant

#### Flex
- description: Flex container
- source: Ant

#### Layout
- description: Page layout (Header, Sider, Content, Footer)
- source: Ant

#### Resizable
- description: Resizable panel
- source: Shadcn

#### Splitter
- description: Split panel
- source: Ant

#### Masonry
- description: Masonry Layout
- source: Ant (v6)

#### Affix
- description: Fixed position
- source: Ant

### Creative extensions

#### BentoGrid
- description: Bento box layout (Apple style)
- source: Common

#### BrokenGrid
- description: Intentional Asymmetric grid
- source: Unusual

#### OffsetLayout
- description: Uneven columns (2fr 1fr)
- source: Common

#### OverlappingStack
- description: Z-index layered placement
- source: Common

#### DiagonalGrid
- description: Diagonal
- source: Unusual

#### CollageLayout
- description: Image/text Collage Layout
- source: Unusual

#### SplitScreen
- description: Uneven Split Hero (Text/Visual) (70/30, 60/40)
- source: Common

#### FullBleed
- description: Full-width section
- source: Common
