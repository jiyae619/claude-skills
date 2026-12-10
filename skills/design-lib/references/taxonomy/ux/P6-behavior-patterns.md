<!-- source: vibedesignlab.net/dictionary/ux-taxonomy v0.3, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# UX Taxonomy, Part 6: Behavior Patterns

Patterns that guide user behavior within an individual screen

## Data Management

Data CRUD and state management interactions

#### Undo / Redo
- description: Undo/redo
- promptExample: Undo/Redo for every edit
- scope: State history

#### Auto-save
- description: Autosave
- promptExample: Autosave on change + "Saved"
- scope: DB writes, feedback

#### Manual Save
- description: Manual save
- promptExample: Save button + unsaved-changes warning
- scope: Leave prevention

#### Inline Validation
- description: Inline validation
- promptExample: Validate immediately when leaving a field
- scope: Form UX

#### Optimistic UI
- description: Optimistic UI
- promptExample: Reflect in the UI before the server, roll back on failure
- scope: Front-end state management

#### Drag and Drop
- description: Drag and drop
- promptExample: Change order/position by dragging items
- scope: DnD library

#### Multi-select + Bulk Action
- description: Multi-select + bulk action
- promptExample: Checkbox selection → bulk bar
- scope: Selection state management

## Information Disclosure

Patterns for progressive disclosure and loading of information

#### Progressive Disclosure
- description: Progressive disclosure
- promptExample: Staged reveal from basic to advanced
- scope: Conditional display

#### Responsive Disclosure
- description: Responsive disclosure
- promptExample: The next field changes dynamically based on the previous choice
- scope: Conditional form logic

#### Chunking
- description: Chunking
- promptExample: Phone number separation 3-4-4
- scope: Input format

#### Skeleton Loading
- description: Skeleton loading
- promptExample: Structure Silhouette before load
- scope: Loading UX

#### Lazy Loading
- description: Lazy loading
- promptExample: Load on entering the viewport
- scope: Performance optimization

#### Placeholder Content
- description: Placeholder
- promptExample: Guide with example text/images
- scope: Form UX

## User Assistance

UI patterns and guides that help users

#### Forcing Function
- description: Forcing function
- promptExample: Force typing the name before deleting
- scope: Confirmation UI, validation

#### Contextual Help / Tooltip
- description: Contextual help
- promptExample: ? icon → explanation on hover
- scope: Help UI

#### Coach Mark / Spotlight
- description: Coach marks/spotlight
- promptExample: UI highlight + speech bubble
- scope: Onboarding UI

#### Keyboard Shortcuts
- description: Keyboard shortcuts
- promptExample: ⌘K search, ⌘N new item
- scope: Shortcut bindings

#### Personalization
- description: Personalization
- promptExample: Recommendations based on usage history
- scope: Recommendation algorithm, feed

#### Customization
- description: Customization
- promptExample: Rearrange dashboard widgets
- scope: Save logic, DnD

#### Conceptual Model
- description: Conceptual model
- promptExample: Folder > file metaphor
- scope: IA structure, labeling

## Mobile & Gesture

Touch-based interaction patterns

#### Pull to Refresh
- description: Pull to refresh
- promptExample: Pull down to refresh
- scope: Mobile interaction

#### Swipe Actions
- description: Swipe actions
- promptExample: Swipe left→delete, right→archive
- scope: Mobile gestures

#### Long Press / Context Menu
- description: Long press
- promptExample: Long press for a context menu
- scope: Mobile interaction

## Utility Actions

General-purpose utility interactions

#### Copy to Clipboard
- description: Copy to clipboard
- promptExample: Copy button → "Copied" toast
- scope: Utility

#### Favorite / Bookmark
- description: Favorites/bookmarks
- promptExample: Heart toggle → add to list
- scope: DB, state toggle

#### Share Action
- description: Share action
- promptExample: Choose copy link/SNS/email
- scope: Share modal

#### Dark Mode Toggle
- description: Dark mode switch
- promptExample: Choose from system/light/dark
- scope: Theme state, CSS

#### Language Switcher
- description: Language switch
- promptExample: Dropdown → applied immediately
- scope: i18n

#### Real-time Collaboration
- description: Real-time collaboration
- promptExample: Simultaneous editing + cursors + conflict resolution
- scope: WebSocket, CRDT

#### Banner Blindness
- description: Banner blindness (caution)
- promptExample: Show important notices inline, not as banners
- scope: Notification placement

#### Debounce / Throttle
- description: Debounce/throttle
- promptExample: 300ms debounce on search
- scope: API call optimization
