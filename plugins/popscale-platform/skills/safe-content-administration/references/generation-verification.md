# Verify Generation Before Reporting

Use this workflow after generation, after editing generated content, and before
claiming existing content is platform-generated. It also applies to each content
root created or reused by a Journey. This reference defines reporting rules, not
a new MCP tool or authority to regenerate, overwrite, or publish.

## Read the evidence

1. Keep the intended OAuth-selected company and requested output scope explicit.
   Record every requested root, artifact and language before checking results;
   do not shrink the scope to only the rows that succeeded. Treat tool errors,
   `isError`, missing scopes and incomplete reads as unverified work.
2. Read `content_detail` and relevant components after the operation. Check the
   root, revision, visible saved fields, language and stable IDs. Product MCP
   omits Roleplay `evaluation_instructions` and Coaching `agent_prompt` and
   `evaluation_instructions`, including nested request/error projections. Do not
   fetch their text through another route. Assess their saved state through
   server metadata only.
3. Read `get_content_freshness` for that same root. Preserve `available`, each
   artifact's server-returned `key`, status and execution overlay. An empty or
   unavailable artifact list means no evidence, not that everything is current.
4. For every registered artifact, read the linked request with
   `generation_request_detail` and its complete `generation_request_steps`.
   Verify `generation_request_id`, `generation_step_id`, `generated_at`, the
   request's target, and the exact step ID with `status=completed`. For the
   three redacted instructions, also require `status=current`,
   `output_modified=false` and no execution overlay; this verifies saved-output
   metadata, not hidden text quality. A skipped step does not prove generation.
   Use the server's links, not name similarity:
   an artifact named `cards` can link to a step named `initial_cards`.
5. Also check every request started for the current operation, even if freshness
   still references an older successful request. Show overall request status
   separately from individual successful parts. A `partial`, failed, cancelled,
   running or reviewable request must never produce a blanket success claim.
6. If content changes during these reads, refresh and reconcile the evidence.
   Report verification at the observed revision, not as a permanent guarantee.

Readiness measures publicability; freshness measures changes relative to a
baseline; provenance measures origin. **Never infer platform generation from
green readiness, a filled field, `current`, or a timestamp alone.**

When a Roleplay reports "Update required" after completed steps, inspect every
freshness row and dependency. Count `source_changed` and
`source_changed_and_output_edited` as stale; count `output_edited` separately.
Name exact artifact keys, not changed source fields without their own artifact
row. Completed steps prove historical generation, not currentness. Check revision
history before blaming generation order: later UI writes may change dependencies.
A `Manual Ui` entry on opening proves a write, not intent; flag a suspected UI/backend
issue. State unknown chronology/writer; suggest server ordering only after excluding
later writes. Preserve curated visible fields. Edited protected outputs trigger the
generation-only stop below. Review readiness separately; reuse scoped intent
while retaining platform-required approvals.

## Interpret each part

| Evidence | Permitted report |
| --- | --- |
| Bound completed step, generation timestamp, unchanged output | Platform-generated; report freshness separately |
| Same bound evidence plus `output_edited`, `source_changed_and_output_edited` or `output_modified=true` | Historical generation followed by an edit; generation-only outputs additionally have a workflow failure and cannot be called synchronized |
| `source_changed` with bound generation evidence | Platform-generated from an older source; not up to date |
| `legacy_unknown` | Origin unknown; never call it generated or directly authored |
| `not_generated` | Not generated according to the available artifact evidence |
| Missing linkage, unreadable request, missing artifact or unknown status | Generation not verified; state the missing evidence |
| `execution_status=generating` or `generation_failed` | New attempt running or failed; do not reuse the old baseline as proof of the new attempt |

Execution overlays can replace request/step IDs while retaining an older
`generated_at` and output baseline. Resolve the current operation before making
a generation claim for that artifact. A manually entered value is only known to
be directly authored when a confirmed write and readback/history prove it;
missing generation IDs do not establish that origin.

Manual override applies only to requested fields allowed by both the live
contract and [format policy](content-format-map.md), never generation-only
outputs even when explicitly requested. Explain provenance consequences, use
only exposed confirmation fields, and read back saved values and freshness.

`source_changed_and_output_edited` on a generation-only output is a workflow
failure, not successful synchronization. The same stop applies to `output_edited`
or `output_modified=true`, including when linkage is missing or a generation
attempt is still running. Historical provenance may remain valid; it does not
verify the current edited text. Report the failure separately, do not activate
the affected root or its Journey, and follow the supported platform regeneration
flow when authorized. Do not regenerate unknown or edited content merely to
make a read-only report green. If draft creation or regeneration is unavailable,
leave the blocker explicit and never repair the text manually.

## Native languages and media

Episode and Flashcard translation rows can expose `current` and `generated_at`
without request/step links. Episode audio may have no freshness row. Do not
invent missing IDs or infer media provenance from a filename, timestamp or URL.
The step-status tool does not promise output snapshots, media IDs or hashes.

For language/audio operations, verify target, language, completed step and actual
variant/media through component reads. Report those observations narrowly. Without
binding evidence, say exact origin is unverified; do not claim unchanged output or
script/audio correspondence. Missing native provenance does not authorize rebuilding.
[Episode identity corrections](episode-speakers.md) require Script input edits,
platform regeneration and script/audio verification before publication. Otherwise,
missing native provenance alone does not block separately authorized publication
passing readiness and plugin checks. Script review proves no audio listening.

## Local evidence check

Hosts with local Python can run the packaged, standard-library-only checker:

```text
python3 <skill-directory>/scripts/verify_generation_evidence.py < evidence.json
```

Use host-local private temporary storage or stdin; never commit or upload real
evidence to a repository, public Docs, or another service. The checker makes no
network calls or writes and emits no source content, names or error payloads.

The input is a local envelope, not an MCP request:

- `root`: the intended `content_type` and `object_id` from verified discovery.
- `requested_artifacts`: every artifact key in the agreed scope. Retain an
  unavailable requested part, such as audio, so it cannot disappear from the
  report. These are artifact keys, not assumed tool arguments.
- `freshness`: the successful data object from `get_content_freshness`.
- `requests`: data objects from `generation_request_detail` for both linked
  baselines and all requests in the current operation for this root.
- `step_results`: matching data objects from `generation_request_steps`, each
  containing its original `request_id` and complete `steps` list.
- For a Coaching input update, `coaching_inputs_changed: true` and
  `coaching_regeneration_request_ids`: the server-returned IDs of regeneration
  requests started after the final input edits. These are local workflow context,
  not MCP fields. The checker includes both instruction artifacts in scope and
  requires both to link to these new requests. Empty IDs mean regeneration is
  pending/blocked, not permission to reuse old successful evidence.

Check transport errors first. Copy evidence exactly, retaining all linkage,
status and step counts. Omit unnecessary content, names and error messages.
Verify company, target type and scope independently. The checker cannot
authenticate JSON, detect missing work or infer type from IDs. Unlinked native
rows stay unverified.

Exit zero means a report exists. Require `can_report_requested_generation_complete`,
inspect `generation_only_workflow_failures` and each `workflow_status`. Coaching
input edits also require `coaching_input_regeneration_complete=true`. Check
visible saved results separately. Only supplied artifacts are covered. Before
activation inspect every protected output on each affected root.

### Guard a proposed manual write

Before root or component create/update calls containing `fields`, hosts with
local Python must run:

```text
python3 <skill-directory>/scripts/verify_generation_evidence.py --check-manual-write < proposed-arguments.json
```

Use private stdin. The offline guard checks `content_type` and `fields`
names only, without echoing values. Exit 2 means invalid input. Exit 3 blocks
protected fields even with confirmations. Never silently omit them and claim
success. Exit 0 still requires authorization, schema and nested payload checks.
All routes exclude generated outputs, including null, empty or embedded Episode
`script` and variant `script_text`. Edit `model_steering` under normal rules.

Without local execution apply identical checks before writing or reporting,
disclose the skipped checker and leave missing evidence unverified.

## Final report

Translate review flags into concrete checks: question/answer alignment, language,
card count and source accuracy as applicable. Separate a verified manual
description from generated instructions/cards; unknown origin is not a failed
job or proof of manual authorship. Say “review the description before publishing”
when relevant, rather than presenting `needs_review` or provenance codes alone.

Give one concise row per requested part: current content name, artifact/language,
generation state, provenance, freshness, and missing evidence or next action.
Add verified Journey context when useful. Keep supporting request/step IDs and
revisions in the internal evidence; include technical identifiers in the answer
only when the user explicitly requests them for diagnostics or an audit.
Keep readiness and draft/published status separate. For a Journey, include each item and reused root; a generated plan is
not proof that its child content was generated. Do not claim “everything is
platform-generated” while any requested part is edited, stale or unverified.
