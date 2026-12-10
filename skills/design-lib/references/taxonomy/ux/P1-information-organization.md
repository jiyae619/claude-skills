<!-- source: vibedesignlab.net/dictionary/ux-taxonomy v0.3, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# UX Taxonomy, Part 1: Information Organization

By what logic is the service's information classified?

## Organization Schemes

By what criteria is information classified? Directly affects DB sorting, category structure, and filter design

#### Alphabetical Scheme
- description: Alphabetical scheme (alphabet/가나다 order)
- promptExample: A glossary is Alphabetical
- scope: DB sorting, index UI

#### Chronological Scheme
- description: Chronological scheme
- promptExample: A blog feed is Chronological, newest first
- scope: DB ORDER BY, feed UI

#### Geographical Scheme
- description: Geographical scheme
- promptExample: A store locator is Geographical
- scope: Location DB, map UI

#### Topical Scheme
- description: Topical scheme
- promptExample: Help is Topical: account/billing/shipping
- scope: Category structure, navigation

#### Task-oriented Scheme
- description: Task-oriented scheme
- promptExample: An admin is Task-oriented: order management/product registration/analytics
- scope: Menu structure, routing

#### Audience-specific Scheme
- description: Audience-based scheme
- promptExample: Separate entry points for students/professors/admins
- scope: Permission design, routing branches

#### Hybrid Scheme
- description: Hybrid Layout scheme
- promptExample: Top level Topical, lower levels Task-oriented
- scope: Multi-layer IA design

## Organization Structures

In what structure are relationships between pieces of information expressed? Directly affects DB trees, routing, and sitemaps

#### Hierarchy
- description: Hierarchy
- promptExample: 3 levels: major category > mid category > detail
- scope: DB tree, routing, sitemap

#### Flat Hierarchy
- description: Flat structure
- promptExample: 8 top-level sections, minimal sub-levels
- scope: GNB design, tab structure

#### Deep Hierarchy
- description: Deep structure
- promptExample: Categories nested 5 levels
- scope: Breadcrumbs, drill-down

#### Polyhierarchy
- description: Polyhierarchy
- promptExample: A product belongs to several categories at once
- scope: DB many-to-many, multiple paths

#### Hypertext Structure
- description: Hypertext structure
- promptExample: Wiki-style non-linear, free links between documents
- scope: Bidirectional link DB

#### Database / Relational Model
- description: Relational model
- promptExample: Metadata-based, accessed through dynamic filters
- scope: DB schema, dynamic filters

#### Faceted Classification
- description: Faceted classification (facets)
- promptExample: 3 facets: category/price range/brand
- scope: DB index, filter UI

#### Social Classification
- description: Social classification
- promptExample: Classification based on user tagging
- scope: Tag DB, tag input UI

## Metadata & Vocabulary

A management system for the data that describes and classifies content

#### Metadata
- description: Metadata
- promptExample: An Article with category, tags, creation date, author
- scope: DB column design

#### Content Model
- description: Content model
- promptExample: Article (title, Body, thumbnail, category[])
- scope: DB schema, CMS

#### Content Type
- description: Content types
- promptExample: Article, Tutorial, Case Study
- scope: Content management, templates

#### Controlled Vocabulary
- description: Controlled vocabulary
- promptExample: Only admins can add categories
- scope: Admin features, DB enum

#### Taxonomy (Data)
- description: Taxonomy (data)
- promptExample: Product categories: major > mid > minor
- scope: DB tree, category management

#### Folksonomy / Tagging
- description: Folksonomy / tagging
- promptExample: Free tagging + automatic suggestion of popular tags
- scope: Tag input UI, tag cloud

#### Cross-referencing
- description: Cross-references
- promptExample: Automatic linking of related content
- scope: Data relationships, recommendation UI
