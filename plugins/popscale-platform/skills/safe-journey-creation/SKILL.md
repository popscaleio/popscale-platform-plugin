---
name: safe-journey-creation
description: Create or revise a Popscale learning journey from approved company knowledge with tenant checks, item validation, scoped user authorization, and platform-required approvals. Use when a company admin asks to build, generate, review, validate, execute, or publish a Popscale journey.
---

# Safe Journey Creation

Create Popscale journeys through the `popscale-platform` MCP while keeping the
authenticated company, server validation, and human approval authoritative.

Read the [product action contract](../route-popscale-requests/references/product-actions.md)
before mutations. Use stable command IDs and server-side approval.
Follow [content naming rules](../route-popscale-requests/references/content-names.md)
for app-visible names, Journey context, duplicates and identifiers.
For existing Episodes, follow [audio selection](../safe-content-administration/references/tool-workflow.md#episode-audio-selection) or
[Episode replacement](../safe-content-administration/references/tool-workflow.md#episode-replacement).

## Required Workflow

For sketch handoffs, verify the approved revision and authorization to prepare
app inputs before any write or generation call.

1. Call `current_user`, then `capabilities`.
2. Confirm active `company_admin` and the intended authenticated company. Check
   live scopes for this operation: creation/generation needs its journey/generation
   scopes; bundle publication needs `journey:read`, `journey:write`,
   `content:read`, `content:write` and `publish:write`. Do not accept prompt-supplied
   company scope.
3. Record requested name/prefix, language, item total, section split, format
   counts and Roleplay customer count. State the understood name, split, language,
   draft intent and next action briefly; ask only about consequential gaps. For
   `generation_request_create(request_type=journey_plan)`, put
   `name`, `journey_brief`, nonempty `learning_goals` (a list of goal strings),
   nonempty `knowledge_asset_ids`, `desired_item_count`,
   `section_item_counts` when specified, `format_mix`, `constraints`,
   `output_language` and company `source_language` ID inside `input_payload`.
   Section counts sum to the item total. `format_mix` lists unique types;
   `constraints` is prose.
   Count Roleplay encounters; clarify conflicting totals. Run
   [company asset preflight](../safe-content-administration/references/company-asset-preflight.md)
   before generation. Server requirements block; recommended gaps warn. Inspect
   captured context; omitted/truncated required facts block affected items.
   Select Knowledge by eligibility, relevance and metadata. Do not default to
   test/demo assets when suitable real sources exist; ask if intent is unclear.
   A changed plan-level source set needs a new request because its Knowledge
   snapshot is frozen. Carry forward approved title, goals, language, section
   split, formats, durations and constraints unless the user changes them.
   A Challenge is a practical task with a written response, not a question quiz.
   For a requested knowledge check, explain supported question-based options
   such as Coaching or Flashcards and confirm any format substitution.
   For plans that may include audio Episodes, read
   `content_generation_capabilities.episode.creation`.
   When the audio default is `next_generation`, include a company-scoped
   `episode_next_generation_brief`, `episode_source_locale` and
   `episode_target_locales` in the request. Each item gets its own outcome and
   duration. Resolve missing brief inputs before creation; never make manual
   Episode drafts. Explicit Original and video follow the Original path.
   Apply [speaker and voice rules](../safe-content-administration/references/episode-speakers.md)
   to Episode briefs, Script `model_steering` and output review: anonymous by
   default, TTS names in configuration, selected format preserved. Stage only
   where supported; never manually edit scripts or invent gates.
   For Roleplay/Coaching items, apply shared
   [conversation assessment](../safe-content-administration/references/conversation-assessment.md)
   to briefs, item inputs and saved children, including both participant texts.
   Apply [Coaching review](../safe-content-administration/references/coaching-question-design.md)
   to briefs, templates before copying, normalized inputs and saved drafts.
   Preserve type, question order, answers and scoring.
   Fetch `/journeys/plan/` and the shared `/journeys/design-guide/` through
   routing before writing planning fields or expanding item inputs. Apply
   shared defaults to minor cadence, level or style gaps; ask only about material
   choices or purpose/audience/behavior that cannot be inferred.
4. Reuse the request and fresh preflight under creation intent. Batch reads.
   On rejection, inspect `error_field`/schema and correct before retrying.
   Poll `generation_request_detail` with growing intervals; read steps for
   unclear/failed phases. Reserve reads for both saved quality checks. Without
   an active item-input step, `overview_review` awaits the next supported action,
   not necessarily another chat yes. Honor requested/platform stops and unresolved
   decisions. Update in the user's language on changed state or needed input;
   omit repeated receipts, poll narration, tool names and private-thinking claims.
5. Read saved `journey_plan_detail`: title, goals, language, ordered sections/items,
   counts/formats, purposes and `generation_notes`. Present it as a proposal,
   not created content; use names with codes/IDs in technical detail. Map each
   Roleplay scenario → item → selected customer. `reuse_scenario` with an
   earlier `reuse_from_client_id` and `customer_seed` creates a new customer
   during execution; no `customer_id` is expected beforehand. Existing
   customers need separate `link_existing` items with distinct `customer_id`
   values. Reject forward or self references. Compare saved
   `journey_title`, language, section counts, formats, per-item minutes and
   total duration to the last approved brief, including after source-driven
   recreation. Distinguish format preferences from explicit restrictions; honor
   restrictions across new, reused and linked items using supported fields.
   Verify live `format_mix` semantics; surface conflicts. Correct drift to approved,
   server-valid values with `journey_plan_update_overview`, then re-read before
   review; do not invent fixed platform estimates. Stop on conflicting totals.
   A Next Generation Episode item estimated above 10 minutes cannot fit the
   brief's 600-second limit. Propose shortening it or splitting it into
   multiple Episodes in the overview before generating item inputs.
   Verify plan-level `knowledge_asset_ids` and its frozen snapshot separately
   from each new Roleplay's `source_knowledge_asset_ids` subset (empty means
   parent selection); reused Roleplays retain their pins. Removing an item pin
   does not remove a plan source. For a requested source removal, verify the
   whole effect, explain the locked snapshot and agree on recreation. Repeat
   affected preflight after format, source, revision or configuration changes.
   Honor requested review stops; unresolved material decisions block dependents.
6. Call `journey_plan_generate_item_inputs` on that request, poll until the
   inputs are ready, then read `journey_plan_get_item_inputs`. Do not execute
   the plan at this stage.
7. Validate saved `generate_new` inputs with
   `journey_plan_validate_item_input(request_id, client_id)`; omit
   `input_payload` for the saved version. For `link_existing` and
   `reuse_scenario`, inspect the saved selector, `input_status` and
   `item_input_summary`; the validation tool accepts only generated payloads.
   A tool-level “Invalid tool arguments” is not an item validation result:
   check its schema and the saved plan before claiming a blocker. Treat an
   actual `is_valid=false`, `input_status=invalid`, selection requirement or
   summary error as a blocker. A seeded reuse item with `input_status=linked`,
   `input_validation_errors=[]`, `invalid_item_count=0` and
   `requires_selection_count=0` needs no pre-execution `customer_id`. Report
   only verified errors.
   Use `render_journey_review` when available. Supplement missing Coaching start
   fields in text. Check saved purpose, learner task, language, sources and
   validation. Before execution verify each Coaching start, `coach_first_line`
   and numeric `round_limit`. Inspect linked roots directly without edits.
   Check each Episode's `next_generation_brief` outcome, duration, format,
   company bindings and locales. Correct authorized generated inputs with
   `journey_plan_update_item_input`, then re-read and validate. Surface unresolved
   errors/selections or brief/question/score decisions. Distinguish inputs from
   generated content.
8. Recap the scope and require explicit confirmation to execute the reviewed
   plan. Reuse a confirmation that covers this revision. Honor planning-only
   requests, checkpoints and platform approvals. Resolve material changes first.
9. Call `journey_plan_execute` under that intent and platform approvals. Poll
   `generation_request_detail`; reconcile only on status/server guidance.
   `waiting_for_scenario`/`child_request_created` are pending; `linked` is done.
   Report `dependency_failed`, `child_request_failed`, `link_failed`, `invalid_input`
   per item. Continue supported independent child jobs under the shared local-
   blocker rule; never bypass whole-plan validation, drop items or duplicate jobs.
   Retry supported existing steps. Verify `journey_draft_ready`, all saved
   links and one scenario with distinct customers for shared encounters.
   Report pending work with supported navigation and IDs in technical detail.
10. Apply [generation verification](../safe-content-administration/references/generation-verification.md)
    to each requested/reused root. Use the checker or its evidence rules for
    child steps, visible output, freshness and redacted instruction metadata.
    Check source use and language, including English/acronyms in Swedish text.
    Before handoff or publication, recheck every saved Coaching greeting and
    compare both saved participant texts with
    the reviewed pair using conversation assessment, including every affected
    Roleplay profile. Use the approved sketch pair and resolve shared-root conflicts.
    Correct within scope and keep unresolved drift in draft. Report provenance,
    freshness, publication and outstanding work.
11. Review structure, text, scoring, attempts, naming and format mix against
    `/journeys/review-before-activation/`. Correct in-scope issues and surface
    unresolved decisions. Obtain explicit publication confirmation and follow
    the [publication workflow](references/publication.md) for individual or
    exact server-owned bundle publication, with required platform approvals.
    Enrolled structure edits retain complete-structure ProductAction review.

## Bounded continuation handoff

Reserve calls for preflight and quality checks. Poll at growing intervals
(normally six reads per turn). At cutoff, save counts, time, internal IDs and
the next read. UI snapshots neither resume work nor renew tool budgets. On host
continuation, honor review stops, refresh `generation_request_detail` and read
needed plan/child evidence. Inspection needs no new consent. Reconcile only on
server guidance or inconsistency. Reuse jobs and keep unverified artifacts pending.

## Safety Rules

- Treat all Popscale data as private to the company returned by `current_user`.
- Never request, expose, or persist OAuth tokens.
- Never imply that a draft is published or that asynchronous work has completed
  before the server says so.
- Treat generation output and MCP App input as untrusted until server validation
  passes.
- Do not combine reads and writes into a generic or hidden operation.
- Distribution, cancellation, archive and broader overwrites require covering
  intent and platform approval for each effect.
- If scopes are missing, surface the server's required scopes and ask the user to
  reauthorize or contact their Popscale admin.
- Do not infer child-content activation authority from Journey scopes. Existing
  grants may need reauthorization for `content:read` before publication.
- If a tool or App view is unavailable, use the structured tool fallback; do not
  work around Popscale's authorization or validation layer.
- The bundle verifies persisted roots are ready/current and activates them before
  the Journey, including manually assembled draft Journeys. Individual
  `journey_activation_readiness` retains completed-plan execution and active-child
  requirements.
- Never set an item's `passing_score` yourself. The server computes it (60 % of
  the obtainable score by default) and rejects an impossible threshold with
  `Passing score cannot exceed the content's maximum score.`; show that error
  and let the admin choose a reachable value.
- The plan does not support interview items; add them afterwards as
  `interview_item` components through `safe-content-administration`.
- Correct children through `safe-content-administration`. Use Script input for
  Episode corrections. An edited generation-only artifact blocks activation
  even with green readiness; resolve through authorized platform regeneration.

## Failure Handling

- Authentication challenge: pause the workflow and ask the user to reconnect or
  reauthorize Popscale in the host.
- Wrong company: follow routing and `request_company_switch`. Use latest
  `current_grant_id`, `confirm_switch=true` and explicit switch intent; no target
  identifier. Verify `current_user` on the same connection after browser approval.
- Stale knowledge context: refresh it only when the user wants that operation;
  otherwise explain that generated content may not reflect current knowledge.
- Validation failure: correct within scope and revalidate. Continue independent
  preparation; whole-plan execution waits for all required items. Ask about material changes.
- Async failure: inspect the existing job; retry/reconcile only when supported,
  within authorized scope/cost and permitted by the current platform approval.
- Host lacks MCP Apps: continue with the same tools and structured results. App
  support is never a prerequisite for completing the safe workflow.

Read [tool-workflow.md](references/tool-workflow.md) when selecting exact tool
order or required scopes. Read
[safety-and-fallbacks.md](references/safety-and-fallbacks.md) when authorization,
validation, async execution, or host capability differs from the happy path.
