# V1 implementation tracker

Last updated: 2026-12-19

## Episode audio selection — local candidate

- Route existing proposals from content and Journey workflows to one
  company-scoped audio review. Keep Episode replacement and publication separate.
- Include `episode_select_audio_bulk` in the Product Actions v1 tool fixture.
  Preserve host versions, server URLs, OAuth scopes and runtime limits.
- The contract pins the backend implementation in `additive_tool_sources`.
  Before a separate release, verify compatible backend and review UI deployment,
  and run the [audio scenarios](evaluation/safe-content-administration.md#one-audio-review-across-episodes)
  in clean hosts. Live writes require dedicated test company authorization.

## Shared Episode replacement — 1.6.14

- Route existing Journey Episode replacement to company content administration.
- Guide candidate selection, one human review of selected Journeys, per-Journey
  receipts and separate original Episode lifecycle actions.
- Verify the authenticated production Product MCP exposes candidate and
  dependency reads, audio selection, bulk replacement, archive and deletion.
- Verify the flow in staging with one newly generated Swedish audio proposal
  and one approval for ten synthetic Journey drafts. Check playback, placement
  and completion rules, then archive the original after its last dependency is
  removed.

## Coaching conversation start

- [x] Add start order and participant preview to the Journey sketch. Show
  unresolved starts by exercise and track, including previews of older sketches.
- [x] Require exact saved-draft readback for direct creation and Journey
  handoff, including reused Coaching sessions and both instruction outputs.
- [x] Cover both starting orders, missing and contradictory inputs, Coach
  first line placeholders and ten regional variants in local tests.
- [ ] Run the [Test Company participant trials](evaluation/coaching-conversation-start.md)
  after dedicated authorization. Verify who actually speaks first and what the
  participant hears. Saved fields and current instruction metadata establish
  persistence and freshness. Trial evidence establishes runtime behavior.

## Journey sketch release — 1.6.13

- Add a file-capable sketch skill that renders a local JSON plan into branded
  participant and reviewer HTML. Include proposed Roleplay dialogues, expected
  outcomes and assessment evidence in the reviewer view.
- Include a reviewer scenario matrix with profile links for Journey and
  independent practice Roleplays. Verify the approved plan and reviewer
  revision before authorizing app input preparation.
- Keep review artifacts in private workspaces. The repository has generic
  implementation, approved brand assets and synthetic test fixtures.
- Check both views locally. Verify the approved handoff with synthetic Coaching
  and Roleplay inputs in a dedicated staging tenant, stopping at saved and
  validated inputs.
- Record clean-host OAuth and behavioral acceptance separately from package
  validation and staging verification.

## Plugin release 1.6.12

- [x] Merge the authorized bulk-role source and prepare the next release from
  current main, including the already merged Journey publication and shared
  Journey design guidance.
- [x] Align both host manifests, Claude marketplace, validator and package-test
  versions. Keep all MCP URLs, OAuth scopes and runtime limits unchanged.
- [x] Verify the production catalog contains all three bulk tools and
  `journey_publish_bundle`. The existing connection lacks admin scopes;
  unavailable tools were not called or bypassed.
- [x] Verify authorized dedicated-staging native and MCP role jobs through
  committed receipts, complete role-owned permissions and preserved unrelated
  roles/own units/access. Live native coverage used eight test memberships;
  larger batches and excluded-row scenarios have synthetic coverage.
- [x] Pass all 94 release-version package tests, tag validation, public Docs
  smoke, whitespace checks and final public/private-boundary review.
- [ ] Verify a clean committed bundle build and the published release assets.
- [ ] Merge the release preparation PR, push annotated tag `v1.6.12`, and verify
  the release workflow, archive, public skills JSON and checksum.
- [ ] Fresh Codex/Claude installation, restart and full behavioral acceptance
  are not executed. Existing-connection discovery and application tests do not
  prove clean-host behavior or new first-party snapshot adoption. Existing
  conversations retain their frozen profiles.

The following source-preparation sections record earlier candidate status;
version 1.6.12 includes both the bulk-role and Journey publication guidance.

## Bulk role assignments — local candidate

- [x] Add a reachable conditional bulk workflow for exact explicit people,
  roles and responsibility units; retain individual assignment safeguards.
- [x] Distinguish a human-approved selected subset and durable job acceptance
  from per-person verified completion. No chat return or generic execution is
  required after the dedicated approval.
- [x] Preserve stable command/job identity, failed-row-only retries, current
  authority and fresh review for materially changed rows.
- [x] Review `safe-journey-creation`: unchanged; organization role assignment
  neither publishes content nor overrides participant selection rules.
- [x] Bind the three additive tool names to local backend source
  `0936586da3dae778525583396af14106648685d6`; source identity does not assert deployment.
- [x] Pass all 94 package tests, release validation, public read-only Docs MCP
  smoke and whitespace checks. Runtime text is 22,979 words and 177,746
  characters across 30 reachable files, within the unchanged limits; the bundle
  requires 110 product tools.
- [ ] Verify compatible deployment and authorized clean Codex/Claude behavior
  before a separately approved release.

The manifest version, OAuth scopes, six skill entrypoints, exact MCP endpoints
and hard runtime limits remain unchanged. No plugin release or customer write
is part of this local implementation. Compacted single-assignment wording
retains its complete preview/source/receipt requirements.

## Unified Journey publication — unreleased candidate

- [x] Route supported whole-Journey publication to `journey_publish_bundle`;
  preserve individual `content_activate` / `journey_activate` approvals.
- [x] Document Coaching/Roleplay-only v1, current child freshness, deduplicated
  roots and exact human review. Unsupported or denied bundles never fall back
  to bypass their server checks.
- [x] Require explicit automatic-assignment inclusion even with zero candidates
  or paused rules. Preserve saved rules and distinguish queued from delivered.
- [x] Define exact-hash committed-receipt verification and original-command
  recovery; no generation or debit is part of publication.
- [x] Add package-dependency checks and synthetic clean-host scenarios.
- [x] Bind the additive tool to backend source
  `704c4a8df0daaef816c0249cea5e190ddcad2f8a`.
- [x] Resolve the source candidate against current main and run all 93 package
  tests, release validation, public read-only Docs MCP smoke and diff checks.
  Runtime text is 22,617 words across 29 reachable files, under main's existing
  23,000-word cap; the bundle requires 107 product tools.
- [ ] Verify compatible backend and human-review deployment, then execute the
  authorized clean Codex/Claude cases before plugin publication.

This is an explicitly authorized source merge, not deployment or live-host
proof. The released manifest version remains 1.6.11; manifest capabilities,
OAuth configuration and both exact MCP endpoints remain
unchanged. The additive source revision identifies the implemented tool; it
does not assert deployment. Backend deployment, application acceptance and
plugin release remain separate events.

## Plugin release 1.6.11

- [x] Prepare the explicitly authorized release from current main, including
  merged role assignment guidance and the earlier Coaching count, contextual
  defaults, scoped authorization and Roleplay briefing changes.
- [x] Align Codex, Claude, marketplace, validator and package-test versions.
- [x] Verify compatible production application deployment and the production
  catalog entry for `admin_membership_role_units_add`; keep both exact MCP
  endpoints unchanged. The smoke-test grant lacks admin scopes, so that command
  correctly remains unavailable to this connection.
- [x] Pass all 90 package tests, release/tag validation, whitespace checks and
  public Docs MCP smoke. Existing OAuth identity/capability, bounded content
  search/detail and department-grouped Journey reads succeed without writes.
  The aggregate is suppressed; no sufficiently large cohort was verified.
- [ ] Clean Codex/Claude installation, restart and behavioral acceptance remain
  unexecuted. Existing-connection read-only smoke and package checks do not prove
  exact approval, role-source outcomes or first-party snapshot adoption.
- [ ] Publish the reviewed, validated main commit as annotated tag `v1.6.11`
  through the release workflow; verify the archive and checksummed public skills.
- [x] Keep the separate Journey publication candidate outside this release.

## Full role assignment — 1.6.11

- [x] Route explicit role/responsibility-unit requests to a focused reference
  using `admin_membership_role_units_add`, exact human review and the committed
  `role_assignment_verification` receipt. Existing direct access is not role
  provenance; zero net effects still retain source review.
- [x] Preserve legacy role-label additions and their live host restrictions;
  never substitute them for confirmed role-unit authority. Preserve unrelated
  roles/scopes, affiliations, tier and direct grants.
- [x] Extend required-tool fixture, checksummed dependency coverage, setup,
  installation guidance, capability descriptions and synthetic host cases.
- [x] Review `safe-journey-creation`: unchanged because this is organization
  administration; live Journey authority and publication boundaries still apply.
  Existing Read/Write capabilities, OAuth scopes, MCP URLs, six entrypoints,
  Product Actions v1 and hard runtime limits remain unchanged. Increase only
  the editorial word ceiling to 23,000 for this bounded additional workflow.
- [x] All 90 package tests, release validation, public Docs MCP smoke, local
  Markdown links and whitespace checks pass. The compiled bundle is 22,629
  words / 173,979 characters; hard runtime limits are unchanged.
- [x] Record backend contract source
  `218d3beb8e59c45d657b8c3c3f8688d08fbf734f` for all eight newly required
  administration tool names in the compatibility fixture.
- [x] Verify compatible production backend deployment and prepare separately
  authorized publication with release-version parity.
- [ ] Execute separately authorized clean-host cases and verify new first-party
  profile adoption. No live product write is part of release validation.

## Coaching round count — 1.6.11

- [x] Add numeric count guidance across Coaching design, manual/standalone
  authoring, Journey inputs, saved review and legacy correction.
- [x] Preserve live representation/range, focused scope and paired regeneration;
  neither metadata nor permissive schemas prove runtime round semantics.
- [x] Add synthetic cases. No customer facts, product changes or release included.
- [x] All 87 package tests, both changed-skill validators, release validation,
  public Docs smoke and whitespace checks pass within the runtime word budget.
- [ ] Execute authorized host cases and trial conversations. Product round
  definition, shared validation and UI consistency remain separate decisions.

## Defaults and local blockers — 1.6.11

- [x] Add shared contextual-default and dependency-scoped blocker guidance;
  align writing-guide, Journey, content and Study instructions.
- [x] Preserve material decisions, explicit choices/scoring, company facts,
  access boundaries, whole-plan validation and exact platform approvals.
- [x] Add synthetic acceptance cases for defaults, independent progress and
  atomic/dependent failures. No backend changes or customer writes are included.
- [x] All 87 package tests, four changed-skill validators, release validation,
  public Docs smoke and whitespace checks pass within the runtime word budget.
- [ ] Execute host cases in authorized test environments. Package checks do not
  establish real host behavior; release remains separate.

## Scoped authorization — 1.6.11

- [x] Centralize chat-intent reuse in the shared ProductAction contract. Keep
  exact-proposal approval, expiry/rejection handling, cost and scope boundaries.
- [x] Integrate Journey overview/input checks, in-scope corrections and known
  child publication into the authorized workflow without extra chat gates.
- [x] Align content, Studies, reminders, company-switch intent and retries with
  that principle; keep authenticated platform review and company selection.
- [x] Update previous synthetic expectations and add scoped-authorization cases.
- [x] All 87 package tests, four changed-skill validators, release validation,
  public Docs smoke and whitespace checks pass within the runtime word budget.
- [ ] Run host acceptance cases in authorized test environments; source/package
  checks do not demonstrate live-host behavior. No backend change or release.

## Roleplay participant field boundaries — 1.6.11

- [x] Add a view-scoped field map and shared review for standalone and Journey
  Roleplay authoring, corrections and saved content.
- [x] Preserve necessary participant context, intentional guided support and
  existing role information; separate field readback, UI review, generation
  evidence and trial conversations.
- [x] Integrate the check into normal authoring/readback without an extra user
  review gate; surface only unresolved decisions or missing authorization.
- [x] Add synthetic host acceptance cases; no customer content is included.
- [x] All 87 package tests, both changed-skill validators, release validation,
  live Docs MCP smoke and whitespace checks pass within the existing runtime budget.
- [ ] Execute host acceptance cases and trial conversations in an authorized
  test environment. Source guidance does not establish live-host behavior.
- Product metadata, editor labels, participant-preview UI and semantic warnings
  remain separate proposals; this change implements no product behavior.

## Optional company administration access — 1.6.10

- Setup and shared routing guidance explain independent read and write choices
  and fresh consent for administration access in the target company.
- Package contracts and synthetic host evaluation scenarios cover admin-only
  reconnect guidance and company switches that leave no compatible ordinary scopes.
- Runtime tool names, MCP endpoints and the public Docs boundary are unchanged.
  Publication requires the compatible Popscale production service and the
  release checks in [the release runbook](RELEASE.md).

## Product action review handoff — 1.6.9 release preparation

- [x] Shared contract uses server `review_url`/`next_step`, keeps `action_url`
  machine-only, and distinguishes human approval, execution and native delivery.
- [x] Preserve complete requested input on expired/stale replacement; check prior
  outcome/revision and require a new command/review. No draft workaround or
  replacement after rejection/revocation without new user intent.
- [x] Reviewed routing and Journey skills: both already reach the shared
  contract. No tool name, scope, OAuth endpoint, manifest capability, bundle
  schema or name-only tool fixture change is required. Host manifests, Claude
  marketplace, validator and package version tests are aligned at 1.6.9 for
  the explicitly authorized release; exact server endpoints stay unchanged.
- [x] Setup explains external login/company selection, approval and host return;
  shared synthetic host cases cover active enrolled content, exact continuation,
  replay, expiry, partial proposals, missing route and async outcomes.
- [x] `python3 -m unittest discover -s plugins/popscale-platform/tests -p 'test_*.py' -v`:
  86 tests passed, including `PublicSkillsBundleTests.test_every_mutating_skill_packages_the_same_review_handoff`.
  The shared review reference reaches all five mutating workflows exactly once
  in the checksummed bundle; no approval tool or evaluation source is packaged.
- [x] `python3 scripts/validate_release.py`, `python3 scripts/live_docs_smoke.py`
  and `git diff --check` passed. Public Docs initialization, discovery, search,
  page retrieval and resources remain read-only; no Product MCP call was made.
  Runtime skill text is 21,986 words within the 22,000-word limit.
- [x] Release preparation reran all 86 package tests successfully, plus
  `python3 scripts/validate_release.py --tag v1.6.9`,
  `python3 scripts/live_docs_smoke.py` and `git diff --check`. Endpoint/auth
  boundaries and the source-bound bundle checks remain green.
- [ ] Merge/tag/publication is held until the production backend contract is
  deployed and verified. Release verification records the exact tag, source
  commit, workflow result and published asset hashes separately.
- [ ] Clean Codex/Claude behavioral acceptance remains unverified. Package tests
  do not prove browser or host behavior. Existing conversations keep their
  pinned skill snapshots; publication does not refresh them automatically.
- [x] Proportionate diff review preserves company/actor/origin authority,
  explicit human approval, exact command identity and generation-owner rules.
  No backend code, credentials or customer-specific content enters this public
  release. Already-merged conversation-assessment guidance is included from main.

## Conversation assessment alignment — unreleased

- [x] Add shared Roleplay/Coaching review guidance for observable evidence,
  attainable tasks, consistent reactions and goal-appropriate endings.
- [x] Distinguish reflection, spoken performance, claimed actions and verified
  execution; preserve explicit edit scope and redacted-instruction boundaries.
- [x] Review critical-goal compensation at actual Journey thresholds without
  claiming weights are mandatory-pass rules or changing scores automatically.
- [x] Add synthetic acceptance cases for both intended safety-oriented endings,
  missing evidence, unsupported system work, scoring and unexecuted live trials.
- [x] All 85 package tests, both changed-skill validators, release validation,
  live public Docs MCP smoke and whitespace checks pass. Shared prose is
  consolidated to preserve the existing 22,000-word runtime budget.
- [ ] Live host/trial validation and a separately authorized release remain pending.
  No customer changes or backend implementation are included.

## Company activity and standalone draft delivery — 1.6.8

- [x] Review exact backend PR #493 merge commit
  `28aaf27de1949d778e0da22060dec11636d85ef6`: add company activity summary
  discovery, schema and consumer-tool coverage; align active-membership history
  semantics and complementary suppression with the committed contract.
- [x] Align standalone Coaching/Flashcard payload guidance and follow the saved
  job through terminal generation, verified output and outstanding human review.
  Preserve identity across uncertain responses and host turns; no duplicate job
  or cancellation is authorized by unclear progress.
- [x] Add focused Study publication checks, readable review guidance and
  supported alternatives to ineligible Knowledge; synthetic QA examples contain
  no company content or identifiers.
- [x] All 85 package tests, release validation, four changed-skill validators,
  public Docs MCP smoke and whitespace checks pass. The new tool reaches the
  consumer requirements and runtime instructions remain within 22,000 words.
- [ ] Verify staging's actual cached profile and fresh-session skill source/hash
  through authorized operator metadata. Public release does not establish the
  hosted snapshot. No staging metadata access or host evaluation is claimed.
- [x] Keep the user's editable product instructions untouched. Align both host
  manifests, marketplace version, validator, package test and changelog at
  1.6.8 for the user's requested merge and publication without new host checks.

## Roleplay rule consistency and analysis scope — 1.6.7

- [x] Address staging observations with minimal related customer/rule patches,
  consistent prerequisite states and saved readback; preserve exact edit scope
  and existing generation boundaries.
- [x] State company-activity coverage gaps in the first analysis response;
  restrict comparisons to decision-relevant content and stop when outcomes
  cannot support the comparison. Treat sparse activity as a hypothesis.
- [x] Add synthetic scenarios for contradictory outcomes, precise corrections,
  rename-only edits, partial analytics, suppression and source-grounded coaching
  proposals without creation. No company content or identifiers are included.
- [x] All 85 package tests, release validation, changed-skill validation,
  read-only Docs MCP smoke and whitespace checks pass; the public runtime
  bundle remains within 22,000 words.
- [ ] Behavioral host evaluation remains separate; synthetic scenarios alone
  do not prove host behavior.
- [x] Align host manifests, marketplace version, release validator, package test
  and changelog at 1.6.7 for the requested publication without new host checks.

## Journey staging QA follow-up — 1.6.6

- [x] A fresh staging host flow saved the overview and item inputs, paused for
  both human reviews and created a three-item draft Journey after explicit
  execution approval without argument or transport errors; it neither
  activated nor enrolled the Journey. The
  observed planning, source and final-message gaps are covered by focused
  skill guidance and synthetic scenarios without company content.
- [x] Carry forward accepted title, structure, formats and durations when a
  source change requires a new plan. Compare and correct server-valid overview
  drift before the first review; distinguish frozen plan Knowledge from child
  pins and verify the full effect of source removal.
- [x] Distinguish a practical Challenge from a question-based check and ask
  before changing the learner task. Verify final draft status and saved links,
  use host-provided result controls, and keep pending checkpoints readable.
- [x] Align host manifests, marketplace metadata, release validator and package
  test at 1.6.6. Publish for staging testing without new Codex or Claude host
  checks, as requested.
- [ ] Host-managed turn continuation and frontend progress readability remain
  separate from plugin instructions; UI activity rows are not tool-call counts.

## Journey required goals — 1.6.5

- [x] Match the backend Journey-plan input contract: nonempty `learning_goals`
  string list and `knowledge_asset_ids`, with exact `section_item_counts` when
  requested. Correct rejected payloads from `error_field` without repeating
  unchanged calls or treating an unsaved text outline as the saved overview.
- [x] Add a synthetic 30-call host scenario with both review gates preserved.
- [x] Align Codex and Claude manifests, marketplace metadata, validator and
  package test at 1.6.5. Publish without a detailed postrelease host check as
  requested.
- [x] A fresh staging host session created and executed a draft after both
  review gates without a Journey create argument error. No activation or
  enrollment was performed.

## Journey selector validation and continuation — 1.6.4

- [x] Treat `reuse_scenario` plus an earlier item and `customer_seed` as a
  linked selector before execution; its `customer_id` is assigned later.
  Validate generated payloads with the item-input tool and inspect saved
  selector status and summary errors for linked/reused items. Distinguish tool
  argument failures from server content validation.
- [x] Reuse preflight reads and request identity across host turns; retain the
  overview and item-input review stops. Add synthetic cases for selector
  readiness, tool-call recovery, turn cutoff and Swedish text versus UI labels.
- [x] Keep Ask Popscale messages brief at verified transitions; summarize each
  saved review, point to items needing attention and wait at both review gates.
  Add a synthetic event and conversation case. Host receipt and localized
  activity/job labels belong to the frontend.
- [x] Align manifests, marketplace metadata, release validator and package
  test at 1.6.4; retain the public 22,000-word bundle bound.
- [ ] Run clean host evaluations on the updated skill. Automatic continuation
  beyond a host tool limit and UI label localization require host/frontend
  support; this plugin change cannot guarantee either.

## Next Generation Episode routing and Journey Roleplay mapping — 1.6.3

- [x] Route standalone Episodes to `generation_request_create`; retain
  `create_company_content` for other supported roots and follow the selected
  company's reported audio default. Explicit Original and video retain their
  supported path. Align the content, routing and Episode speaker workflows.
- [x] Supply a validated plan-level Next Generation template and locales when a
  Journey may create audio Episodes; inspect and correct each Episode's own
  saved brief before the existing execution confirmation. Flag overview Episode
  items above the 10-minute brief limit before item-input generation.
- [x] Add synthetic scenarios for the company flag, absent brief, manual-create
  rejection, explicit Original and two distinct Journey Episode briefs. Align
  Codex/Claude manifests, marketplace metadata, validator, package test and
  changelog at 1.6.3. Keep the runtime skill bundle within its 22,000-word
  bound after the new Episode contract. MCP URLs and OAuth setup are unchanged.
- [x] All 85 package tests, release validation, live public Docs MCP smoke,
  changed Markdown links and whitespace checks pass on this branch.
- [x] Keep one selected customer per Roleplay Journey item: reuse a new scenario
  with a second customer seed, or link the same existing scenario twice with
  distinct customer IDs. Present a saved overview at the review step, and
  verify the resulting scenario/customer links after execution. Add synthetic
  regressions for both paths and conflicting item totals.
- [x] Backend PRs #483 and #484 merged into staging. Confirm #483's staging
  deploy succeeds before publishing the 1.6.3 tag. Clean Codex and Claude host
  evaluations are omitted for this release as requested.

## Two-stage Journey review — 1.6.2

- [x] Use existing Product MCP plan tools to present and revise the saved
  overview before item-input generation, then inspect and revise item inputs
  before the explicit instruction to create the Journey draft.
- [x] Add synthetic host scenarios for both conversational stops, same-request
  corrections, item drilldown and the structured fallback.
- [x] Align both plugin manifests, the Claude marketplace, package test,
  release validator and changelog at 1.6.2. Existing sessions retain their
  pinned instructions; no backend approval state or product write is added.
- [ ] Clean Codex and Claude host checks are skipped for this release at the
  user's request. Verify the Journey workflow in new staging and main sessions.

## Journey plan fidelity and freshness attribution — 1.6.1

- [x] Preserve requested Journey name, per-section allocation and output
  language through plan review; use the live MCP schema for the parent request
  and complete-overview correction.
- [x] Add synthetic evaluations for plan drift, linked Coaching language drift
  and an unexpected `Manual Ui` write when opening newly generated content.
- [x] Keep progress messages readable and timestamped while preserving IDs for
  same-request continuation; extend the existing continuation evaluation.
- [x] Align both plugin manifests, the Claude marketplace, package tests,
  release validator and changelog at 1.6.1. No MCP URL or OAuth scope changes.
- [ ] Clean Codex and Claude host checks are skipped for this release at the
  user's request. Staging and production app behavior remain to be tested;
  no backend/frontend fix or live product write is claimed here.

## Enrolled Journey structure and Roleplay text language — 1.6.0

- [x] Route edits to an existing enrolled Journey through
  `journey_structure_get` and one `journey_structure_update` ProductAction,
  preserving stable IDs and requiring UI approval before execution.
- [x] Require a resolved company `source_language_id` for intentional Roleplay
  description/education text regeneration, and verify the accepted language and
  saved outputs. Add synthetic host scenarios and package contracts.
- [x] Backend PR #477 and follow-up fixes were promoted by the successful
  controlled production release #481. A read-only Product MCP capability read
  confirmed `journey_structure_get` and `journey_structure_update` available.
- [x] Bump both plugin manifests, the Claude marketplace, package expectations
  and changelog to 1.6.0. Add both Journey structure tools to the public bundle
  contract fixture. No OAuth scope or server URL changes are included.
- [ ] Clean Codex and Claude host evaluations are deferred for this release at
  the user's request. No live product write test is claimed.

## Backend PR compatibility audit — 1.5.1

The ten most recently merged backend PRs at review time were #447–#456. The
production promotion is #456; the others landed on staging. Public plugin
impact was checked against the production MCP contract and release boundaries:

| Backend PR | Plugin impact |
| --- | --- |
| #447 Journey Company Admin auto-enrollment | REST/Journey Deployment behavior; no Product MCP mutation tool for this setting. Do not claim the plugin can toggle it. |
| #448 Active content and protected outputs | Update active regeneration guidance and verify three redacted instruction outputs from server metadata. |
| #449, #450, #451 Staging test repairs | No new product tool or workflow contract. |
| #452 Combined Roleplay Knowledge | Verify parallel sources and exact saved pins; keep plan and child selections distinct. |
| #453 Native generation retries | No new plugin tool; retain accepted operation, status polling and one-charge reporting. |
| #454 Saved Knowledge regeneration binding | Explicit Knowledge IDs must match the Roleplay's saved selection. |
| #455 Migration review | No new plugin behavior. |
| #456 Production promotion | Confirms compatible backend release; plugin publication remains separate. |

- [x] Update skills, synthetic scenarios and name-only tool fixture for the
  changed MCP behavior. No new OAuth scope, endpoint or product write is added.
- [x] All 85 package tests, release validator, two skill validators, public
  Docs MCP smoke and whitespace check passed. Production capability reads show
  draft/active generation and the exact-version Knowledge read are available.
- [x] Merged as plugin PR #29. Claude Product MCP OAuth was verified against
  Popscale after backend OAuth discovery fixes #460 and #461 reached production:
  `current_user`, `capabilities`, bounded Journey search, `content_detail`, and
  department-grouped `get_journey_insights` succeeded without writes. A small
  department cohort remained suppressed.
- [x] Codex was switched to the intended Popscale company with its existing
  grant, then passed the same five read-only Product MCP checks. Claude passed
  a fresh `current_user` after page reload with no new OAuth authorization.
- [x] Re-ran all 85 package tests, release validation, and live public Docs MCP
  smoke before publication.
- [x] Release readiness verified for 1.5.1. The tag workflow builds the Claude
  archive and public skill assets; public installation is checked after tagging.
- [ ] Run separately authorized test-company write checks; no live write
  verification is claimed for this release.

None of these PRs introduces a new price or debit path. #453 preserves the
existing accepted operation and single settlement on retry; #448 and #454
reuse existing generation billing. Possible adoption or retention benefits from
#447/#448 are hypotheses, not measured revenue.

## Conversational Episode quality — unreleased guidance

- [x] Extend positive Script input guidance with relevant openings, complementary
  voice contributions, coherent development and content-led variation. Preserve
  company tone, explicit style choices and space for developed turns.
- [x] Review actual saved scripts for engagement, repetition, grounding and
  anonymity without equating text review with audio listening or job completion.
- [x] Prefer review before audio/languages only where the actual operation and
  target support staging. Preserve combined-only creation/Journey/language flows
  and speed preferences; never invent pause endpoints or manually edit scripts.
- [x] Bind review to the current source and bound authorized quality corrections.
  Add synthetic scenarios covering adaptation, granular/combined flows and retries.
- [x] All 80 package tests, release and both skill validators, public bundle
  dependency checks, live Docs smoke and whitespace checks pass.
- [ ] Live host and listening evaluations, and a separately authorized release,
  remain pending. No backend change or customer mutation is included.

## Coaching question design — unreleased guidance

- [x] Share purpose-led question design across standalone and Journey workflows:
  one primary goal, necessary context, natural wording and aligned answers.
- [x] Preserve selected Coaching types and coherent multipart questions. Use
  review signals rather than automatic punctuation-based splitting or quotas.
- [x] Preserve the intended score and verify saved question order and totals;
  require both generated instructions to reflect the final inputs.
- [x] Add synthetic host scenarios for varied purposes, score conflicts,
  semantic alignment, paired regeneration and active-content blockers.
- [x] All 80 package tests, release validation, both changed skill validators,
  public bundle dependency checks, live Docs smoke and whitespace checks pass.
- [ ] Live host evaluation and a separately authorized release remain pending.
  No backend code or customer content changes are included.

## Episode Script input correction — unreleased

- [x] Map Script input to `model_steering`; source `script` and translated/source
  `script_text` are generation-only regardless of exposed editability. Correct
  the format map and both standalone/Journey authoring workflows.
- [x] Extend the offline field guard to root/component create/update payloads
  and report edited Episode scripts as workflow failures. Keep input edits and
  unrelated allowed fields under their existing authorization rules.
- [x] Remove the prior mandatory intermediate pre-audio review gate. Use supported
  platform pipelines, including combined generation, and verify outputs read-only.
- [x] Add positive Script input guidance with coherent, developed turns and
  meaningful speaker changes. Keep technical boundaries in the agent workflow;
  adapt examples, structure and pace to each company, purpose and supported
  format. Cover varied briefs, explicit choices and platform-owned pacing fixes.
- [x] Correct the shared speaker scenarios and add draft manual-repair, payload
  bypass and edited-output cases. No backend implementation or customer mutation.
- [x] All 80 package tests pass, including four new Episode policy/guard tests
  plus expanded protected-field cases. Release and both skill validators pass;
  public bundle dependency checks, `git diff --check` and live Docs smoke pass.
- [ ] Live host tool traces and a separately authorized release remain pending.

## User-facing content names — unreleased guidance

- [x] Link all five skills to shared naming rules: current app-visible titles,
  verified Journey context and visible distinctions for duplicate names.
- [x] Replace instructions to report IDs in routine content, Study, Journey and
  generation summaries. Keep exact IDs, revisions and provenance internally.
- [x] Handle missing titles and discovery scopes without requiring users to find
  hidden IDs; preserve authorization, ambiguity checks and privacy boundaries.
- [x] Add twelve synthetic host acceptance scenarios. All 76 package tests,
  release validation, five skill validators, public bundle dependency checks,
  live Docs smoke and whitespace checks pass.
- [ ] Live host behavior checks and a separately authorized release remain pending.
  No backend change, customer mutation, version bump or release is included.

## Anonymous Episode speakers — unreleased guidance

- [x] Share anonymous-speaker defaults across standalone Episode and Journey
  workflows. Use natural topic-led openings, structural speaker labels and
  separate TTS configuration; no invented or persistent podcast identities.
- [x] Limit named-host exceptions to explicit user-supplied identities. Review
  steering and complete source/translated scripts; distinguish whole-name
  matches from substrings and legitimate subject-matter mentions.
- [x] Superseded the initial intermediate review gate with the Script input
  correction above: platform-owned generation and read-only output verification.
  Preserve existing company preflight/scopes.
- [x] Stop active input corrections without a supported way to regenerate scripts
  and audio together; separate script review, job success, media linkage and
  listening evidence. No customer incident data enters the public package.
- [x] Add shared synthetic host acceptance scenarios for defaults, identity leakage,
  translations, exceptions, missing gates and active/draft corrections.
- [x] All 76 package tests, release validation, both changed skill validators,
  Markdown dependency checks and live public Docs MCP smoke pass. The shared
  policy and scenarios are included in the public skill bundle.
- [ ] Run live Codex/Claude tool-trace scenarios; package checks do not establish
  model behavior or audio quality.
- [ ] Backend support remains separate reported work. No backend code, customer
  mutation, profile feature, manifest bump or plugin release is included.

## Company asset preflight — unreleased guidance

- [x] Journey and standalone generation share one preflight reference, with a
  format requirements matrix, all nine Roleplay customer categories, substantive
  completeness, paginated discovery and saved-value/revision verification.
- [x] Require evidence of actual context inclusion before generation; distinguish
  asset presence and Knowledge hashes from company-source binding. Missing tools,
  material omissions/truncation and stale bindings are explicit blockers.
- [x] Recheck after relevant changes and review source use in both plans and saved
  outputs. Preserve approval/scope boundaries and mandatory paired Coaching
  regeneration; read-only inspection and source preparation remain possible.
- [x] Add shared host evaluation scenarios covering pagination, blank sources,
  missing evidence, changed revisions/mix, conditional configuration, standalone
  retries and actual output review. Public guidance contains no private data.
- [x] All 76 package tests, release validation, both changed skills' frontmatter
  validation, Markdown reference checks and the public Docs MCP smoke pass.
  The shared reference and scenarios are included in the public skill bundle.
- [ ] Run the documented Codex/Claude tool-trace scenarios. Package tests and
  static reference validation do not establish host compliance.
- [ ] Backend enforcement and a supported pre-generation context verification
  surface remain separate implementation work. This guidance deliberately stops
  when live tools cannot prove the required context; it adds no backend capability.
- [ ] Publish separately; no manifest bump, tag or plugin release in this change.

## Live Docs smoke repair

- [x] Replace the retired `/integrations/popscale-mcp/` fixture with the published
  `/integrations/connect-assistant/` guide and its listed resource URI.
- [x] Check exact structured search/page paths, published status and nonempty
  Markdown; reject MCP tool errors explicitly with actionable diagnostics.
- [x] All 76 unit tests pass, including five smoke regressions. Release validation,
  `git diff --check` and the full read-only live Docs MCP smoke pass.
- [x] Preserve public unauthenticated Docs access, tool annotations and protocol
  checks. No endpoint, product mutation, manifest version or release changes.

## Generation-only evaluation outputs — unreleased fix

- [x] Coaching input updates require new platform generation of both instruction
  outputs after the final source edits, even if only one or neither appears
  stale. Known blockers stop new input edits; incomplete pairs block completion
  and activation. The offline checker requires the pair and post-edit request IDs.
- [x] Exclude Roleplay/Coaching `evaluation_instructions`, Coaching `agent_prompt`,
  and Challenge `evaluation_prompt` from manual plugin writes, including explicit
  rewrite requests and schema-provided override confirmation.
- [x] Add dependency regeneration/draft-blocker handling and align the format
  map, tool flow, reporting, safety guidance, and Journey child-content boundary.
- [x] Add an offline field guard to the existing evidence checker, plus explicit
  workflow-failure reporting for edited protected artifacts. This is a host-side
  aid, not a server-enforced write prohibition or a new MCP tool.
- [x] Add synthetic regressions and host scenarios for active and draft content,
  manual rewrite requests, green readiness after editing, and ordinary manual
  fields. No customer data or incident identifiers enter the public package.
- [x] Local validation passes: 64 unit tests (including 17 new behavioral
  regressions), `scripts/validate_release.py`, `quick_validate.py` for both
  changed skills, and `git diff --check`. Review includes pre-activation checks
  for protected outputs outside a prior report's scope.
- [x] The legacy Docs smoke path failure is resolved by the separate repair
  above. This public documentation check is not a generation test.
- [ ] Run clean Codex/Claude tool-trace evaluations in an authorized dedicated
  test company. Automated local tests do not establish live host behavior.
- [ ] Release separately. No manifest version bump, tag, backend change, live
  content repair, or customer mutation is part of this fix.

## Public skill distribution — 1.3.1 candidate

- [x] Deterministic committed-source JSON/checksum builder and tag-release assets.
  Complete recursive Markdown text is included; private host instructions,
  configuration, executables and customer content are outside the artifact.
- [x] Routing, content, Journey and Interview skills link the shared Product
  Actions v1 contract. Existing OAuth/public Docs endpoints remain unchanged.
  Setup/capability metadata reviewed: no additional scopes or host capabilities.
- [x] Compatibility fixture and consumer contract documented, including refresh,
  provenance, cached fallback, immutable conversations and version rollback.
  Backend PR #438 consumes the assets; publication is a separate dependency.
- [x] `python3 -m unittest discover -s plugins/popscale-platform/tests -p
  'test_*.py' -v`: 54 tests pass, including seven bundle regressions covering
  reproducibility, reference closure, content hashes, size/path limits, actual
  committed provenance, dirty inputs and symlinks. `python3
  scripts/validate_release.py` and `git diff --check` pass.
- [x] Live Docs smoke passes after the separate current-guide repair above.
  Clean host evaluations/OAuth smoke remain manual release checks and were not
  run here.
- [ ] Separate approval, merge and public release remain required. No release,
  backend deployment, price/feature activation or maintenance action performed.

## Study design quality — unreleased guidance

- [x] Add a conditional authoring reference to `safe-interview-administration`
  for new Studies and substantial redesigns, preserving focused-edit scope.
- [x] Cover conditional probes, completion by information rather than question
  quotas, transitions, respondent choice, relevant extraction, time expectations,
  and the boundary between interviewing and coaching.
- [x] Add separate authoring-host and respondent-conversation evaluation cases.
  Design review, publish readiness, and observed behavior remain distinct.
- [x] Align with the companion public Studies guide using synthetic examples.
  No customer evidence or runtime implementation is included in the package.
- [x] Package checks pass: 47 unit tests, `scripts/validate_release.py`, skill
  `quick_validate.py`, and `git diff --check`. PyYAML for the skill validator was
  installed in a temporary directory, without a package dependency change.
- [ ] `scripts/live_docs_smoke.py` reaches search but fails its legacy canonical
  path assertion for `/integrations/popscale-mcp/`, as already recorded for the
  1.3.1 candidate below. The script is unchanged; this guidance does not fix the
  existing smoke-test mismatch. No conversation behavior is validated by it.
- [ ] Evaluate in clean Codex and Claude hosts and run authorized synthetic
  conversations in a dedicated test company. These checks are not replaced by
  package validation and are not claimed as completed by this change.
- [ ] Review and release separately; no manifest version change, tag, runtime
  change, backend deployment, or customer Study mutation is included here.

## Generation verification — 1.3.1 candidate

- [x] Shared evidence rules connected to content administration, Journey
  completion and private product-state routing. Readiness, freshness and origin
  are reported separately for every requested artifact.
- [x] Local standard-library evidence checker with synthetic regressions for
  populated ready fields with unknown origin, edited output, partial requests,
  newer failed attempts, missing native linkage and incomplete/mismatched reads.
  It performs no network requests, writes, or product actions.
- [x] Current Product MCP read contracts reviewed. No endpoint, tool, OAuth scope
  or backend change is needed for this conservative reporting improvement.
  Existing native language/audio evidence limitations are explicit.
- [x] Routing and safe-journey-creation updated; manifest capabilities and setup
  reviewed with no new scope/capability requirement. Host manifests and the
  Claude marketplace are aligned at candidate version 1.3.1.
- [x] Validation: `python3 -m unittest discover -s plugins/popscale-platform/tests
  -p 'test_*.py' -v` (47 tests); `python3 scripts/validate_release.py` and
  `git diff --check` pass. A focused independent read review found no actionable
  issues. Python coverage validates the checker/package, not host LLM behavior.
- [ ] `python3 scripts/live_docs_smoke.py` fails at the canonical integration
  path assertion in the search result. The same failure was reproduced with
  the unmodified main script. Initialization and tool listing pass; later page
  and resource assertions were not reached. No Docs code changed here.
- [ ] Clean Codex and Claude evaluations of the new scenarios and read-only
  OAuth smoke tests remain release checks; they were not run in this PR work.
- [x] 1.3.1 tagged 2026-09-22.
- [ ] Review, merge, tag and publish 1.4.0 separately. This candidate performs no
  backend deployment, migration, maintenance-mode action or customer mutation.

## Complete

- [x] Separate public Docs MCP and authenticated Platform MCP.
- [x] Exact production endpoint packaging for both servers.
- [x] Codex and Claude manifests share one plugin root.
- [x] Codex and Claude marketplace metadata included.
- [x] Minimal routing skill chosen and documented; no duplicated docs content.
- [x] Safe journey skill remains product-only.
- [x] Docs status metadata is respected by routing policy.
- [x] Customer installation, verification, and troubleshooting documented.
- [x] Package contract and release validation implemented.
- [x] Live Docs MCP initialize, tools, search, pages, and resources smoke covered.
- [x] Production OAuth verified manually in Codex against company Popscale.
- [x] Production custom-connector flow verified manually in Claude Cowork.
- [x] Migration review: no database or migration changes.
- [x] Deployment review: repository publication does not trigger maintenance.
- [x] Official Popscale logo packaged and covered by manifest contract tests.
- [x] Interview Admin Product MCP downstream impact reviewed against the
  stabilized backend contract.
- [x] Portable Interview administration skill added for current-state reads,
  focused edits, invitation safety, and bounded insights.
- [x] Routing, capability metadata, setup/OAuth consent guidance, evaluation
  scenarios, and package contract tests updated for Interview scopes.
- [x] `safe-journey-creation` reviewed and intentionally unchanged because the
  Journey tool and safety contract did not change.
- [x] Interview plugin delivery remains package-only: no MCP App, backend deploy,
  database migration, or maintenance mode action is included.
- [x] Granular Company Content Product MCP downstream impact reviewed against
  the backend contract deployed to staging at `44735b3`.
- [x] Portable `safe-content-administration` skill added for bounded discovery,
  root/component CRUD, usage/history/freshness, targeted regeneration, language
  generation, and explicit activation.
- [x] Roleplay customers/questions/objections/decision rules/criteria, Episode
  script/media state, Flashcard cards/translations/languages, and existing
  Journey sections/items mapped to stable-ID workflows and eval scenarios.
- [x] Routing, capability metadata, setup/OAuth consent guidance, security
  model, release validation, and package contract tests updated for
  `content:read`, `content:write`, `generation:read`, `generation:write`, and
  `publish:write`.
- [x] `safe-journey-creation` updated only for the new `content:read` requirement
  on child-content activation. Journey plan/execution, MCP App, and final Journey
  publication remain unchanged; existing-Journey component edits route to
  `safe-content-administration`.
- [x] `safe-interview-administration` reviewed and intentionally unchanged
  because the Interview contract did not change in this backend slice.
- [x] Content plugin delivery remains package-only: no MCP App, backend deploy,
  database migration, maintenance mode, or plugin release is included in this
  PR.
- [x] Company Usage and Journey Insights downstream impact reviewed against the
  backend contract deployed green to staging at `d5c90e0`.
- [x] Portable `company-usage-insights` skill added for `get_journey_insights`,
  `list_journey_members`, `get_member_journey`, `get_content_outcomes`, and
  `list_content_attempts` through `usage:read`.
- [x] Aggregate-first department/role comparisons, bounded member/attempt
  drilldown, small-cohort suppression, tenant authority, PII minimization,
  pagination/window/row guards, and current versus historical metric semantics
  documented and covered by evaluation scenarios.
- [x] Title-only analytics resolution uses company-scoped
  `search_company_content` under optional `content:read`; known-ID analytics
  remain `usage:read`-only and never guess prompt-supplied IDs.
- [x] Routing, Codex/Claude metadata, setup/OAuth consent, security model,
  release smoke guidance, and package contracts updated for usage insights.
- [x] `safe-content-administration`, `safe-journey-creation`, and
  `safe-interview-administration` reviewed and intentionally unchanged: the new
  contract is read-only analytics, while `get_content_usage` remains an
  authoring dependency/impact check.
- [x] Usage-insights plugin delivery remains package-only: no MCP App, backend
  deploy, migration, maintenance mode, or plugin release is included in this PR.
- [x] Browser-confirmed company-switch Product MCP downstream impact reviewed
  against the production backend contract for `request_company_switch`.
- [x] Routing, Journey, Interview, content-administration, and usage-insights
  guidance updated to stop reads/writes on a mismatch, require explicit link
  creation confirmation, and verify the selected company on the same connection.
- [x] Setup, installation, security documentation, evaluation scenarios, and
  package contracts cover target-free tool input, stale replay, expired links,
  and preserved OAuth access and refresh tokens.
- [x] Company-switch plugin delivery remains package-only: no MCP endpoint,
  OAuth scope, MCP App mapping, database migration, backend deploy, or
  maintenance-mode action is included in this PR.

## Public repository release

- [x] GitHub repository created as public.
- [x] Initial V1 branch pushed and reviewed through PR.
- [x] Required CI check enabled and green.
- [x] `v1.0.0` release and Claude archive published.
- [x] Clean Codex install from public GitHub marketplace verified.
- [x] Clean Claude marketplace install from public GitHub repository verified.
- [ ] `v1.0.1` logo patch and archive published.
- [x] `v1.1.0` Interview administration package reviewed, merged, tagged, and
  published after the backend contract is deployed and host smoke tests pass.
- [x] `v1.2.0` granular company-content and usage-insights package reviewed,
  merged, tagged, and published after production backend availability and clean
  host smoke tests.
- [x] `v1.3.0` company-switch package reviewed, merged, tagged, and published
  after the production switch page is available and clean Codex/Claude host
  smoke tests pass.

## Manual directory gates

- [ ] Stable public privacy-policy URL published.
- [ ] Stable public terms-of-service URL published.
- [ ] OpenAI domain/challenge verification completed if requested.
- [ ] Claude connector/domain verification completed if requested.
- [ ] Registered production application ID available before adding `.app.json`.
- [ ] Clean OpenAI directory install proves both required connections.
- [ ] Clean Claude directory install proves both required connections.

Directory gates are intentionally separate from the public GitHub V1 release.

## Feedback, navigation and activity — 1.5.0 released

- [x] Reviewed implementation handover and exact public tool schemas at backend
  source commit `6873727260192ebe956bac0b8925a04d8324a62c` (2026-09-22).
- [x] Added feedback submission and authorized-review workflow; added typed
  navigation and actual activity guidance, with routing from the existing route skill.
- [x] Preserved Product Actions v1 envelope and public bundle schema; extended
  required tool inventory and six-skill dependency closure.
- [x] Prepared host metadata at 1.5.0 and synthetic host evaluation scenarios.
- [x] Local validation: 85 unit/contract/package tests, release validator, skill
  and plugin validators, live Docs MCP smoke, and git diff --check passed.
  Committed public asset/archive hashes and build evidence are recorded in the
  plugin PR rather than embedded in the source used to derive their hashes.
- [x] Production discovery exposes feedback, ProductAction and navigation tools
  after the 2026-09-25 backend deploy; optional feedback tools remain grant-scoped.
- [ ] Clean Codex/Claude OAuth and behavioral checks; separately authorized writes
  only in a dedicated test company. No live write verification claimed here.
- [x] Merged, tagged and published 1.5.0 separately from the backend and
  frontend deploys. Existing first-party sessions keep immutable snapshots.

## Shared Journey design — candidate (2026-11-30)

- Canonical public method: `/journeys/design-guide/`, `journey-design/1.0`.
- Routing supports chat-only iteration without product jobs; authenticated
  reads and supported writes retain their product boundaries and approvals.
- Explicit format restrictions apply to new, linked and reused items. Counts,
  source evidence and self-contained tasks survive handoff; pedagogical
  recommendations adapt to audience and goal.
- Backend method adoption and external-plan handoff improvements are reported
  separately. No backend changes, host acceptance or release claimed.
- Synthetic acceptance cases: `docs/evaluation/shared-journey-design.md`.
- Local verification: 93 unit/contract/package tests, release validation, both
  changed skill validators and live read-only Docs MCP smoke passed. Runtime
  text: 22,844 words within the existing 23,000-word ceiling (29 files).

## Participant-text review — unreleased

- Journey sketches show both pre-start fields and findings by exercise and
  track. A deliberately omitted preparation field has a private review reason.
- Journey handoff and direct creation use the same text review, focused
  generation, and comparison against fresh root readback.
- Shared Roleplay review checks every profile against both saved texts, tracks
  each field's provenance and review status, verifies assessment dependencies
  after Description changes, and checks profiles, criteria and scores after
  a correction.
- [Test Company acceptance procedure](evaluation/participant-text-review.md)
  covers both paths, three fictional customer profiles and participant views.
  Live writes and pre-start checks require explicit confirmation in Test Company.

## Coaching greetings — unreleased

- Apply one greeting rule to standalone and Journey Plan creation, MCP
  completion and activation review. Keep Roleplay customer openings separate.
- Compare each saved variant with the reviewed greeting and verify that
  corrections preserve all other inputs. Use the existing post-edit
  generation evidence checks for both Coaching instructions.
- [Synthetic host and listening cases](evaluation/coaching-first-line.md)
  cover meaning, length, template reuse and active edits. Live corrections
  and listening trials remain pending in an authorized test company.
