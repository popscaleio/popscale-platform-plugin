# Content Administration Tool Workflow

Discover live schemas with `capabilities`. Apply generation-only exclusions
even to technically editable fields.

## Identity and discovery

Authenticate. Verify role and OAuth-selected company with `current_user`,
enabled tools and missing scopes with `capabilities`.

| Tool (`content:read`) | Purpose |
| --- | --- |
| `company_assets_list`, `company_asset_detail` | Page assets and verify saved values/revisions |
| `search_company_content` | Search bounded root summaries |
| `list_company_content_references` | Resolve company languages, departments, models, voices and tags |
| `content_detail` | Read root or addressable child, editable fields and root revision |
| `list_content_components`, `get_content_component` | Page stable IDs, inspect one component within its root |
| `get_content_usage` | Check Journey and department usage |
| `list_content_history` | Page bounded MCP/admin change summaries |
| `get_content_freshness` | Check artifact freshness and regeneration hints |

Read detail before mutation. Preserve pagination and history availability.
`get_content_usage` lacks filters and pagination. Retry truncation once with
`limit` matching the larger count (maximum 100). Keep totals and flags.
Stop if the retry is still truncated and exact details matter.

## Focused authoring

| Tool (`content:read`, `content:write`) | Mutation boundary |
| --- | --- |
| `create_company_content` | One allowlisted draft except Episodes |
| `content_update` | Allowlisted scalar root or addressable child fields |
| `create_content_component`, `update_content_component`, `delete_content_component` | Single component, preserve siblings. Check usage/revision before deletion |
| `reorder_content_components` | Entire bounded sibling order |
| `set_content_departments` | Complete company department assignment set |
| `archive_company_content` | Non-destructive inactive/archive state |

New Episodes require `generation_request_create` (`generation:read`, `generation:write`).

Use the latest root `revision` where the schema exposes `expected_revision`.
Refresh root detail after success. Active-content edits
require `confirm_active_edit=true` only on tools whose live schema exposes that
field, when the exact active edit is authorized. Component deletion requires
`confirm_delete=true`. `archive_company_content` does not accept
`confirm_active_edit`; it requires `confirm_archive=true` and may require
`confirm_learner_impact=true` with authorized learner impact and any required
platform approval; do not duplicate chat consent already covering that impact.

Use component CRUD for a single roleplay customer/question/objection/decision
rule/criterion, flashcard/card translation, or unused Journey section/item.
For enrolled Journeys, `journey_structure_get` (`journey:read`) precedes
`journey_structure_update` (`journey:read`, `journey:write`); execute only an
approved action with `product_action_execute`. See
[content-format-map.md](content-format-map.md).
Episode script variants are read-only to the agent even when component CRUD
exposes writable fields. Change Script input (`model_steering`) and use platform
generation for source scripts and translations; never patch generated text.
Exclude all generation-only outputs in [content-format-map.md](content-format-map.md)
from manual payloads, including creation. Use the local `--check-manual-write`
guard described in [generation-verification.md](generation-verification.md) when
available before `content_update`; a failed guard prevents the call.

## Episode audio selection

For existing Next Generation proposals use one `episode_select_audio_bulk`
(`content:read`, `content:write`, `journey:read`). Supply `language_id` and
`journey_id` for current Episodes, unique `episode_ids` (1–50) for specific
Episodes, or both for a subset. Skip existing audio unless explicitly
replacing it (`replace_existing=true`). Show the old file and affected Journeys.

Present `preview.audio_review` in Journey order with titles, language,
durations, script revisions and skip or expiry reasons. Match protected
`episode_audio_candidates` listening links by candidate ID. Preselect only
the sole `can_select=true` proposal per Episode. Let the user choose alternatives
or omit rows in the signed-in embedded review or one `review_url`.
One approval applies all marked files atomically. Never call `product_action_execute`,
generate, swap Episodes, publish or assign for this batch.

Read `product_action_get`. On supersession report changed rows and request
fresh review of the entire selection. Verify `result.rows` against saved
detail. Report selected files, durations, skips, status and activation blockers
per Episode. If unsupported, offer separate `episode_select_audio` reviews
with individual execution.

## Episode replacement

Read both Episodes' `episode_dependencies` and replacement `episode_audio_candidates`.
Show shared impact, language, duration, script revision, protected listening
links and stale reasons. Use the user's exact candidate. Review any existing
audio overwrite separately.

Read `journey_structure_get` for each proposed Journey. Use
`journey_replace_episode_bulk` only when every current placement of the original
in each proposed Journey is in scope. For fewer placements, offer a supported
targeted edit. Review up to 50 Journeys per action. Agree on a smaller selection
or separate reviews for larger requests. Offer `review_url` to choose Journeys
and apply the selection with one approval in Popscale.
Read `product_action_get` for committed rows and `episode_dependencies` for
remaining links. Refresh superseded proposals. With no bulk review available,
ask before making separate Journey edits.

Check `episode_dependencies` before lifecycle actions. `episode_archive` takes
`episode_id` and `command_id`. `episode_delete` also requires explicit permanent
deletion intent and `confirm_permanent_delete: true`. Each uses its own review
and server-owned revision. Execute the approved action and verify its receipt.

## Dependency changes and generation-only outputs

Include BOTH Coaching instructions in authorization for any input edit,
regardless of freshness. Reuse covering intent. If regeneration is forbidden or
unavailable for the current status, stop before editing. Report already saved
inputs as incomplete until both outputs are verified.

Select existing-root subparts by intent and check live support.

| The user wants to | Subpart | Effect on saved content | On an existing Roleplay |
| --- | --- | --- | --- |
| Change how a Roleplay is judged (weighting, tone of feedback, a rule) | `evaluation_instructions` | Rewrites the instruction only | Run after the source edit; no extra confirmation |
| Change Coaching inputs of any kind | `agent_prompt` + `evaluation_instructions` | Rewrites both instructions | Always the pair; see the Coaching rule above |
| Change the scoring criteria themselves | `evaluation_criteria` | Deletes every criterion and creates a new list; totals change | Disclose replacement; reuse covering intent, otherwise ask |
| Change the situation, goal or setting of a Roleplay | `setup` | Rewrites scenario fields the user did not name | Disclose all rewritten fields; ask if beyond authorized scope |
| Add customers to a Roleplay | `customers` | Appends; existing customers and Journey links remain | Use the requested count; ask only if missing or changed |
| Refresh learner-facing text after a source change | `description`, `education_text` | Rewrites those texts only | No extra confirmation |
| Change an Episode's content or speaker rules | `script` (then audio) | Regenerates script, marks translations stale | Edit `content` / `model_steering` first |

Never queue several subparts because you are unsure which one applies; ask.
`evaluation_criteria` and `setup` are the two that discard work the admin may
have done by hand. Disclose replacement and ensure the authorized scope covers
it; a narrow field edit cannot authorize that broader rewrite.

1. Identify whether the requested source/component changes affect a protected
   output using current detail, freshness, dependency hints, and capabilities.
   Examples include customer, criteria/points, goals, or coaching-source edits.
   Before an active edit, include any known regeneration limitation in the
   learner-impact review so source changes are not presented as a complete fix.
2. After source mutations, refresh root detail/revision and
   `get_content_freshness`. If a generation-only output is affected, call
   `content_generation_capabilities` and choose only supported subparts.
3. If generation is supported for the current status and authorized, queue
   `content_regenerate_subparts` for the affected outputs. If authorization or
   the required monitoring/write scopes are missing, report that specific
   blocker before dispatch. For other formats, a source-only edit or “keep
   everything else” request does not silently authorize extra generation.
   Coaching input updates always include the required pair; preserve unrelated
   fields and do not expand the refresh to description or education text.
4. Draft and active roots can regenerate in place when the selected subpart is
   supported. A live `available: false` result still blocks the call; do not
   demote, clone or reassign content to work around it. For Roleplays, read the
   saved combined Knowledge selection before regeneration. Explicit
   `knowledge_asset_ids` must match those saved IDs; the server freezes their
   approved pinned versions, even if a newer draft version exists. Change the
   saved selection separately, with revision and active-edit checks, if that is
   the user's intent. Do not substitute all assets from a Journey plan.
5. Follow the returned request with `generation_request_detail` and
   `generation_request_steps`. Verify each affected artifact against its linked
   completed step, then read freshness again. Read visible saved results, but
   use metadata only for redacted Roleplay/Coaching instruction outputs. If a
   source changes during active generation, the stale step fails without saving
   it; refresh and reconcile before a separately authorized retry.
   For Coaching, bind BOTH outputs to the regeneration request(s) started after
   the final input edits. Do not substitute a pre-edit successful request or
   accept only one completed instruction. Record `coaching_inputs_changed=true`
   and `coaching_regeneration_request_ids` in the local checker envelope, keeping
   these host-side fields out of MCP arguments.
6. Report source changes actually saved, generation completed/pending/blocked,
   and readiness, freshness, and provenance separately. Stop activation and
   synchronized-output claims on an edited generation-only artifact even if
   readiness is green. Do not disable an already active object without authority.

Never use `content_update` on the generation-only output itself, including when
generation is unavailable, fails, or the user explicitly asks for manual text.

## Review before activation

The public checklist `/journeys/review-before-activation/` and the language
guide `/content/language-in-exercises/` are the review criteria for
learner-facing text and Journey structure. Server readiness checks structure
and thresholds; the checklist covers what readiness cannot see (placeholder
text, question counts, [Coaching greetings](coaching-question-design.md#coach-first-line),
dashes, jargon). Check automatically and
correct in-scope issues through focused tools. Public checklist wording does not
add per-finding consent; group only unresolved/out-of-scope decisions.

## Generation

For Episodes, apply [speaker and voice rules](episode-speakers.md) in Script input
before dispatch. Platform generation owns scripts, translations and audio. Use
the supported pipeline, including combined operations; inspect saved outputs
read-only afterward. Do not require an invented intermediate review gate or
repair a generated script manually.

For a new Episode, use `generation_request_create(request_type=episode)`;
`create_company_content(content_type=episode)` is unavailable. Read the selected
company's `content_generation_capabilities.episode.creation`. If its audio
default is `next_generation`, supply a versioned `next_generation_brief`,
`source_locale` and company-language `target_locales`; resolve voice and claim
bindings from that company. The server applies this default when mode is omitted.
Send explicit `generation_mode: "original"` only on request; video uses Original.
Missing brief data blocks creation, without manual or Original fallback.
Preserve the idempotency key across uncertain responses and verify the accepted
request and steps; its mode survives later flag changes.

The [company asset preflight](company-asset-preflight.md) applies when a new
exercise is created, not to targeted regeneration, language/media work or
retries on an existing root. For those, check the dependencies of the selected
subpart and verify the saved output afterwards.

The dependency workflow above owns targeted regeneration, including status,
consent, source binding and evidence checks. `content_regenerate_subparts` needs
`content:write` and `generation:write`; Roleplay `description`/`education_text`
also need company `source_language_id`, retained on replay.
For Episode/Flashcard languages, resolve references and use
`content_language_generate` with `content:read`, `content:write`, `generation:write`.
Voice discovery uses `gemini_tts_voices_list`. Both status tools and voice
discovery require `generation:read`; never queue unmonitorable work. Retry/cancel
only in supported states, within authorized scope/cost and platform approval.
Ask if retry/cancellation intent is missing or consequences change; do not infer
cancellation or unlimited paid retries from a creation request.

An idempotency key replay is safe only for identical input. A conflict means the
key was already used for different work; create a new key rather than mutating
or bypassing the request.

## Activation

`content_activation_readiness` and `content_activate` require `content:read`,
`content:write`, and `publish:write`. Activation is available for roleplays,
coaching sessions, challenges, episodes, and flashcard decks—not Journeys.
Existing Journey publication remains in `safe-journey-creation` through
`journey_activation_readiness` and `journey_activate`.

Read current detail and freshness for all generation-only outputs on the target
before activation, including outputs outside the earlier edit/report scope.
An edited protected artifact blocks activation even when server readiness is
green. A scoped evidence report does not establish readiness for the whole root.
After Coaching input changes, pending or unverified regeneration of either
instruction also blocks activation, even if neither output is marked edited.
If the required freshness read is unavailable, report the verification blocker
rather than assuming there is no failure.

Present the exact target, current revision/status, readiness checks, unresolved
generation-only failures, and learner-visible consequence. Once no such failure
remains, call `content_activate` with `confirm_publish=true` under covering
publication intent and platform approval; ask only about missing/changed intent. Refresh detail after success.
