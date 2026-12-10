<!-- source: vibedesignlab.net/dictionary/ux-taxonomy v0.3, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# UX Taxonomy, Part 7: State Types

The states that a system or content can have

## State types (State Types)

A list of system states that directly affect conditional rendering and error handling

#### Empty State
- description: Empty state
- promptExample: First use → show guide
- scope: Conditional rendering

#### First Use / Virgin State
- description: First-use state
- promptExample: First screen with no data (distinct from the empty state)
- scope: Conditional rendering

#### Loading State
- description: Loading state
- promptExample: Show skeleton
- scope: Async UI

#### Error State
- description: Error state
- promptExample: Provide a recovery path
- scope: Error handling

#### Success State
- description: Success state
- promptExample: Checkmark + summary + next action
- scope: Completion feedback

#### No Results State
- description: No search results
- promptExample: Offer alternatives
- scope: Search UX

#### Offline State
- description: Offline state
- promptExample: Top banner + cached data
- scope: Offline handling

#### Permission Denied
- description: Access denied
- promptExample: Request button or contact the admin
- scope: Permission check

#### Partial Load State
- description: Partial load
- promptExample: Only some widgets error + retry
- scope: Per-component errors

#### Stale Data State
- description: Stale data
- promptExample: "Updated 5 minutes ago" + refresh
- scope: Data freshness

#### Pending / Processing
- description: Pending/processing
- promptExample: Awaiting review + estimated time
- scope: Async process

#### Rate Limited
- description: Rate limit
- promptExample: Countdown for exceeded requests
- scope: API limits

#### Maintenance
- description: Maintenance state
- promptExample: Show estimated completion time
- scope: Maintenance page

#### Conflict State
- description: Conflict state
- promptExample: Concurrent edit conflict: version comparison
- scope: Conflict resolution

#### Expired / Timeout
- description: Expiry/timeout
- promptExample: Re-login prompt
- scope: Auth management

#### Disabled / Read-only
- description: Disabled/read-only
- promptExample: Not editable: grayed out + reason
- scope: Permission-based UI

#### Above the Fold
- description: Area before scrolling
- promptExample: Place the CTA Above the Fold
- scope: Layout priority
