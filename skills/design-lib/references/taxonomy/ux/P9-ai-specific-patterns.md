<!-- source: vibedesignlab.net/dictionary/ux-taxonomy v0.3, extracted 2026-12-09. English by model translation; original Korean archived. Korean names kept in parentheses as aliases. -->
# UX Taxonomy, Part 9: AI-specific Patterns

Patterns unique to AI interfaces

## AI-specific Patterns

Patterns that directly affect AI feature design, streaming UI, and trust building

#### Prompt Input
- description: Prompt input
- promptExample: Text input → AI response
- scope: Chat UI, API

#### Streaming Response
- description: Streaming response
- promptExample: Real-time display token by token
- scope: SSE/WebSocket

#### Regenerate / Retry
- description: Regenerate/retry
- promptExample: Dissatisfied → generate again
- scope: API re-call, history

#### AI Suggestion
- description: AI suggestion/autocomplete
- promptExample: Suggest the next sentence while typing
- scope: Inline suggestion UI

#### Confidence Indicator
- description: Confidence indicator
- promptExample: Confidence %/color on results
- scope: Result interpretation UI

#### Source Citation
- description: Source attribution
- promptExample: Reference source numbers in answers
- scope: Source UI, data

#### Human-in-the-loop
- description: Human-in-the-loop confirmation
- promptExample: AI suggestion → approve/edit → apply
- scope: Approval flow

#### AI Guardrail
- description: AI guardrails
- promptExample: State what it cannot do
- scope: Error/limit state

#### Conversation Thread
- description: Conversation thread
- promptExample: Multi-turn history management
- scope: Thread DB, chat

#### AI Loading / Thinking
- description: AI thinking
- promptExample: Animation while generating
- scope: Async AI response

#### Template / Preset Prompt
- description: Templates/presets
- promptExample: Select a pre-made prompt
- scope: Template DB

#### Parameter Tuner
- description: Parameter tuner
- promptExample: Tone/length/format sliders
- scope: Settings UI, API parameters
