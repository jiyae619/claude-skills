<!-- source: vibedesignlab.net/dictionary/ux-taxonomy v0.3, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# UX Taxonomy, Part 5: UX Flow Patterns

The prototypes of the paths between screens by which users achieve their goals

## Entry Flows

Service entry and authentication sequences

#### Email + Password Login
- description: Email + password login
- sequence: Form → dashboard

#### Social / SSO Login
- description: Social/SSO login
- sequence: SSO button → OAuth → dashboard

#### Magic Link Login
- description: Magic link login
- sequence: Enter email → confirmation notice → link → dashboard

#### Phone / OTP Login
- description: Phone number/OTP login
- sequence: Number → OTP → dashboard

#### Multi-factor Auth (MFA)
- description: Multi-factor authentication
- sequence: Login → second factor → dashboard

#### Single-page Signup
- description: Single-page sign-up
- sequence: Form → verification → done

#### Multi-step Signup
- description: Multi-step sign-up
- sequence: Account → profile → interests → done

#### Password Reset
- description: Password reset
- sequence: Email → link → new password → done

#### Invite / Referral Flow
- description: Invite/referral
- sequence: Share → recipient signs up → benefit for both

#### Deep Link Entry
- description: Deep link entry
- sequence: Auth check → go directly to content

## Onboarding Flows

Sequences that guide the first-use experience

#### Onboarding Tour
- description: Onboarding tour
- sequence: Coach mark sequence of 3 to 5 steps

#### Onboarding Checklist
- description: Onboarding checklist
- sequence: Profile → first project → invite team

#### Progressive Onboarding
- description: Progressive onboarding
- sequence: Minimal sign-up → gradual collection during use

#### Sample Data Onboarding
- description: Sample data onboarding
- sequence: Start with prefilled data

#### Empty → First Use
- description: Empty state → first use
- sequence: Empty screen → guide → first data entry

## Discovery Flows

Sequences for finding and exploring information

#### Search → Filter → List → Detail
- description: Search→filter→list→detail
- sequence: 4-screen sequence

#### Browse → Category → Item
- description: Browse→category→item
- sequence: Hierarchical drill-down

#### Feed → Detail → Related
- description: Feed→detail→related
- sequence: 3-screen sequence

#### Map → List → Detail
- description: Map→list→detail
- sequence: Map + list + detail

#### Compare → Evaluate → Select
- description: Compare→evaluate→choose
- sequence: Comparison table → detail → CTA

#### Recommendation / Discover
- description: Recommendation/browse
- sequence: Recommendation feed → detail

## Action Flows

Sequences for creating/editing/deleting data

#### Single Form Create
- description: Single-form creation
- sequence: Form → save → return to list

#### Multi-step Wizard Create
- description: Multi-step wizard creation
- sequence: Step 1→...→confirm→done

#### Inline Edit
- description: Inline editing
- sequence: View→edit (same screen)

#### Full Page Edit
- description: Full-page editing
- sequence: Detail→edit→save→return

#### Modal Edit
- description: Modal editing
- sequence: Modal overlay

#### Delete + Confirmation
- description: Delete + confirmation
- sequence: Delete→confirmation dialog→done

#### Delete + Undo (Soft Delete)
- description: Delete + undo
- sequence: Immediate delete→Undo Toast

#### Destructive + Type Confirm
- description: Destructive + typed confirmation
- sequence: Type the name→delete

#### Checkout Flow
- description: Checkout flow
- sequence: Cart→shipping→payment→confirm→done

#### One-click Purchase
- description: One-click purchase
- sequence: Detail→confirm→done

#### File Upload
- description: File upload
- sequence: Select/drag→progress→done

#### Import / Migration
- description: Import/migration
- sequence: Source→mapping→preview→confirm

#### Export / Download
- description: Export/download
- sequence: Format→scope→generate→download

#### Bulk Action
- description: Bulk action
- sequence: Multi-select→action bar→execute→result

#### Configurator Flow
- description: Configurator flow
- sequence: Option A→change in B→result preview

## Management Flows

Sequences for managing settings, permissions, and subscriptions

#### Settings Change
- description: Change settings
- sequence: Settings→change→save/autosave→feedback

#### Profile Edit
- description: Edit profile
- sequence: Profile→edit→save

#### Permission Request
- description: Permission request
- sequence: Pre-prompt→system dialog

#### Role / Permission Mgmt
- description: Role/permission management
- sequence: Member list→change role

#### Subscription Upgrade
- description: Subscription upgrade/downgrade
- sequence: Pricing→confirm→payment

#### Notification Settings
- description: Notification settings
- sequence: On/off toggle by type

#### Account Deletion
- description: Delete account
- sequence: Request→reason→confirm→grace period

## State & Cycle Flows

Cyclical sequences for error recovery, sync, and upgrade

#### Error → Recovery
- description: Error→recovery
- sequence: Error→cause→retry/alternative

#### Offline → Sync
- description: Offline→sync
- sequence: Offline banner→syncing→done

#### Upgrade Prompt
- description: Upgrade prompt
- sequence: Limit reached→pricing

#### Review / Rating
- description: Review/rating
- sequence: Star rating→text→photo→submit

#### Feedback / Survey
- description: Feedback/survey
- sequence: NPS→reason→additional comments
