---
name: route-popscale-requests
description: Route Popscale questions to the public read-only documentation MCP or the authenticated company-scoped product MCP without crossing their security boundary. Use when a user asks how Popscale works, requests public setup or product guidance, mixes documentation with customer data or actions, assigns a person's business role on responsibility units, asks to navigate to a Popscale page, wants to draft or iterate a Journey in chat, or is ambiguous about general information versus authenticated work.
---

# Route Popscale Requests

Keep public documentation retrieval separate from authenticated product data and
actions. This skill supplies routing policy only; it does not duplicate Popscale
documentation or MCP tool descriptions.

Read the shared [product action contract](references/product-actions.md) before any
mutation. Stable command identity and server-side human approval apply alongside
the workflow below; confirmation booleans alone do not approve effects.

Use current app-visible names for exercises, Journeys and Studies in user-facing
answers, lists and confirmations. Apply the shared [content naming rules](references/content-names.md)
for Journey context, duplicate names and internal identifiers.

## Route the Request

1. Classify each part of the request:
   - General product concepts, public setup, public integration guidance, or
     documentation lookup: use `popscale-docs`.
   - Customer records, selected-company state, approved company knowledge, or
     any product action: use `popscale-platform` and its OAuth session.
2. For a broad public question, call `get_docs_overview`. For a focused question,
   call `search_docs`, then call `get_pages` only with canonical paths returned
   by the overview or search result.
3. Read the returned `status`, `owner`, and `last_reviewed` metadata before
   answering. Label `draft` content as draft and unverified, and label `review`
   content as under review. Do not present either as confirmed product behavior.
4. For an authenticated action, follow the relevant product workflow. Use
   `safe-journey-creation` for journey creation/execution and its
   [publication workflow](../safe-journey-creation/references/publication.md). Use
   `safe-interview-administration` for Interview Study authoring, precise
   question edits, invitations, respondent links, run review, or analysis. Use
   `safe-content-administration` to find, create, inspect, or granularly edit
   roleplays, coaching sessions, challenges, episodes, flashcards, or existing
   Journey sections/items, including complete structure changes on an enrolled
   Journey, and for supported regeneration, language, or activation workflows.
   A new standalone Episode uses that skill's generation-request workflow;
   `create_company_content` does not create Episode drafts. New Journey Episode
   items belong to `safe-journey-creation` and its per-item brief review.
   For existing proposals use [Episode audio selection](../safe-content-administration/references/tool-workflow.md#episode-audio-selection).
   To swap Episodes use [Episode replacement](../safe-content-administration/references/tool-workflow.md#episode-replacement).
   Use `company-usage-insights` for company-scoped
   period activity (company summary first), Journey participation, completion,
   mastery, content outcomes, and bounded
   member or attempt drilldown. Use
   [safe-product-feedback](../safe-product-feedback/SKILL.md) for reports and
   authorized review. For destinations/progress, read
   [navigation and activity](references/navigation-and-activity.md).
   For a person's business role and responsibility units, follow
   [role assignment](references/role-assignment.md). A role label or existing
   aggregate access does not prove that assignment is complete.
   For several people under one approval, use the
   [bulk workflow](references/bulk-role-assignment.md) when available.
5. Before authoring new or rewritten input for an exercise, a Knowledge
   document, a Journey brief or a Study, fetch the matching writing guide from
   `popscale-docs` with `get_pages` and shape the input by it:
   `/content/writing-good-input/` for any exercise,
   `/content/questions-that-work/` for questions and reference answers,
   `/content/what-can-be-assessed/` for evaluation criteria,
   `/content/one-situation-many-customers/` for Roleplays,
   `/knowledge/write-a-knowledge-document/` for Knowledge,
   `/journeys/plan/` and `/journeys/design-guide/` for Journey design,
   `/studies/` for a Study, and
   `/content/language-in-exercises/` for the Swedish in every learner-facing
   field. Before activating content or a Journey, fetch
   `/journeys/review-before-activation/` and review against it. The guides
   describe what good input contains, not how the platform processes it. Ask
   only about material gaps; apply shared defaults to minor ones. Never
   put company facts into the docs query; fetch the guide, then draft privately.
   Save through the product workflow when requested.
6. For a mixed request, answer the public portion from `popscale-docs`, clearly
   separate it from the authenticated portion, and obtain product state only
   from `popscale-platform`.
7. If `current_user` returns a different company than the user intended, stop
   product reads and writes and follow the company-switch boundary below. Do not
   route the mismatch through public Docs or treat reconnect as the default.

## Journey design in chat

Discover `/journeys/design-guide/` and record its published method version
(`journey-design/1.0`). If unavailable, state that limit and draft independently
from published guidance and the brief. Use `$journey-sketch` for HTML in
file-capable plugin hosts. Keep sketch work outside the app until the user approves
the displayed revision and authorizes app input preparation. Read company sources
only as requested. Verify the supported handoff through the live product workflow.

Choose formats from goals and source evidence within explicit restrictions.
Distinguish preferences from requirements; preserve exact requested counts or
surface conflicts. Keep each item self-contained, with goal, task, relevant facts,
source support and observable success evidence. Adapt progression and question
counts to the audience; use one primary goal per Coaching question. Distinguish
described decisions from observed actions. At handoff preserve reviewed scope,
formats, questions and sources; platform generation owns scripts and protected
instructions. Continue independent preparation around local factual gaps under
the shared defaults rule.

## Discovery and Polling Discipline

- Search content with a short keyword or a tag, not the full title. If nothing
  matches, try one variant, then list with a status or type filter. Do not
  repeat the same search. For Journey Knowledge preflight, the filtered
  `knowledge_assets_list` read is required after empty topic searches: a search
  miss means no matching title/text, not that the company has no approved,
  active, generation-eligible source. Inspect eligibility in the list before
  claiming that no source exists; report relevant-source gaps separately.
- A tool that `capabilities` marks `available: false` is not callable. Say
  which feature or scope is missing, once. Do not search for the tool again,
  substitute a generic tool, or drive a browser to work around it.
- While a generation request is running, poll with a growing interval and
  report only when the status changes. Do not narrate every read.

## Company Switch Boundary

1. Stop product reads and writes if the connected company differs from the
   intended company. Explain the current company; require explicit switch intent,
   reusing an existing clear request rather than asking again for the link.
2. Call `request_company_switch` with `current_grant_id` from the latest
   `current_user` result and `confirm_switch=true`. The tool takes no target
   company name, company ID, or membership ID.
3. If a `switch_url` is returned, treat it as opaque and present it unchanged.
   The user signs in to the same Popscale account, selects the intended
   membership in the authenticated browser, and confirms the switch there.
   Creating the link alone leaves the current company active.
4. After browser confirmation, call `current_user` again through the same MCP
   connection and verify the returned company before resuming product work.
   Compatible ordinary scopes carry over. When the server returns
   `reauthentication_required=false`, those scopes require no reconnect.
   Report token rotation or revocation only when the server confirms it.
5. On `replay_ignored=true`, refresh `current_user`. Replace an expired/used link
   only under still-valid switch intent and server rules; ask about changed intent.

Admin scopes do not transfer. If the user needs admin access after switching,
follow the optional administration access steps below for the target company.
An admin-only connection receives reconnect guidance without a switch link.
Browser confirmation can also return this guidance when only admin scopes
match the target. In either case the source binding stays active. Follow the
server's guidance and verify the target with `current_user` after reconnecting.

## Optional Administration Access

To add missing admin scopes, the user reconnects `popscale-platform` in their
MCP host and verifies the company and client on the Popscale consent page.
Eligible company admins can select the offered `admin:read` and `admin:write`
options separately under **Extend access**. Both start unchecked. The user
selects only what the work requires and approves in the browser. If a choice
is absent, respect the server's available scopes and current permissions.

These scopes cover permitted company administration, including memberships
and invitations where available. Check live capabilities after consent.
Sensitive changes still require separate Product Action approval in Popscale.

## Boundary Rules

- Never send customer identifiers, customer content, credentials, or OAuth
  material to `popscale-docs`.
- Never use `popscale-docs` for a write, as proof of authorization, or as the
  source of approved company knowledge for a product mutation.
- Never infer missing behavior from a draft, editorial TODO, empty result, or
  unavailable page. State the limitation and, when appropriate, verify actual
  customer state through the authenticated product server.
- Keep `safe-journey-creation` authoritative for its authenticated workflow;
  public documentation does not weaken its company, validation, or confirmation
  checks.
- Keep `safe-interview-administration` authoritative for Interview workflows;
  never send Study content, respondent data, invitation links, transcripts, or
  analyses to the public documentation server.
- Keep `safe-content-administration` authoritative for company content
  authoring. Use `safe-journey-creation` for a new Journey plan or its
  execution/publication, but use the content workflow for edits to an already
  created Journey structure.
- Questions about whether an artifact was generated, edited or is current are
  private product-state reads. Route them to `safe-content-administration` and
  its generation-verification workflow; public docs are not provenance evidence.
- Keep `company-usage-insights` authoritative for private usage analytics.
  `get_content_usage` is a dependency/impact check before content mutation;
  learner outcomes and attempts use the dedicated usage-insights workflow.
  Never send aggregates, member identities, or attempt data to `popscale-docs`.
- Keep company switching on `popscale-platform`. The target membership is chosen
  only in Popscale's authenticated browser flow; prompt-supplied target
  identifiers are never tool inputs or authorization.
- If `popscale-docs` is unavailable, use the public artifacts at
  `https://docs.popscale.io/llms.txt`, `/llms-full.txt`, `/docs-index.json`, or a
  returned `/markdown/...` URL only for public reading. Do not fall back to the
  product MCP for public documentation search.

Read the host evaluation scenarios in the repository's `docs/evaluation/` directory when
validating routing behavior in a host.
