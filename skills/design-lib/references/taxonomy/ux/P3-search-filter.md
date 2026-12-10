<!-- source: vibedesignlab.net/dictionary/ux-taxonomy v0.3, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# UX Taxonomy, Part 3: Search & Filter

How do users find the information they want?

## Search Types

The scope and method of search features

#### Search Zone
- description: Search scope (global/contextual)
- promptExample: Global search + separate in-board search
- scope: Search API scope

#### Faceted Search
- description: Faceted search
- promptExample: Multi-faceted filters for price/color/size
- scope: Filter UI + DB index

#### Advanced Search
- description: Advanced search
- promptExample: By field, date range, boolean
- scope: Search form complexity

#### Federated Search
- description: Unified search
- promptExample: Products + posts + users at once
- scope: Search architecture

#### Instant Search
- description: Instant search
- promptExample: Results update in real time as you type
- scope: Search API (debounce)

#### Scoped Search
- description: Scoped search
- promptExample: Choose a scope (issues/code/PRs) and then search
- scope: Search scope branching

#### Best Bets
- description: Recommended search results
- promptExample: Show editor-recommended items first in the FAQ
- scope: Search result logic

## Filter Patterns

UI patterns for narrowing a result set

#### Sidebar Filter
- description: Sidebar filter
- promptExample: Fixed left filter panel
- scope: Filter layout

#### Top Bar Filter
- description: Top bar filter
- promptExample: Horizontal filter chips/dropdowns
- scope: Filter layout

#### Bottom Sheet Filter
- description: Bottom sheet filter
- promptExample: Mobile filter → bottom sheet
- scope: Mobile filter

#### Filter Chip
- description: Filter chips
- promptExample: Selected filters as chips, removable individually
- scope: Filter state UI

#### Active Filter Summary
- description: Active filter summary
- promptExample: N applied filters + clear all
- scope: Filter feedback

#### Sort Control
- description: Sort control
- promptExample: Relevance/newest/price dropdown
- scope: DB ORDER BY

#### Saved Search / Filter
- description: Saved search/filter
- promptExample: Save filter combinations + alerts
- scope: DB storage, alerts

## Search Results & Assistance

How search results are displayed, and supporting features

#### Search Results: List
- description: Search results: list
- promptExample: Text-centric vertical list
- scope: Result layout

#### Search Results: Card Grid
- description: Search results: Card Grid
- promptExample: Grid of cards with images
- scope: Result layout

#### Search Results: Map
- description: Search results: map
- promptExample: Left list + right map
- scope: Location-based results

#### Search Results: Table
- description: Search results: table
- promptExample: Sortable/filterable data table
- scope: Data-centric results

#### Search with Preview
- description: Search preview
- promptExample: Preview directly in the dropdown
- scope: Search result rendering

#### No Results Page
- description: No search results
- promptExample: Suggested keywords + popular content
- scope: Error handling

#### Recent Search
- description: Recent searches
- promptExample: Show recent searches on focus
- scope: Local storage

#### Trending Search
- description: Popular searches
- promptExample: Trending keyword suggestions
- scope: Recommendation API

#### Infinite Scroll
- description: Infinite scroll
- promptExample: Automatically loads more on reaching the bottom
- scope: Pagination API

#### Load More Button
- description: Load more button
- promptExample: Loads more through an explicit load-more action
- scope: Pagination API
