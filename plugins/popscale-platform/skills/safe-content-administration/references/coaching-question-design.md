# Coaching question design

Apply [conversation assessment](conversation-assessment.md) in both flows.

## Conversation start

Before saving or handing off, show **Vem börjar?** and preview the exact coach
line or participant's first action. Flag unclear order (**Oklar startordning**)
and contradictions. For coach-first with blank or placeholder text (e.g. `–`),
report **Coachens öppningsreplik saknas**. Explicit participant-first requires
a learner-facing action and an empty coach line.

Carry exact `coach_first_line` text through the payload, using a supported
blank value for participant-first. Save the action in a supported learner-facing
field. Map sketch choices to supported fields. Use verified startup controls.
`conversation_starter` contains runtime instructions. Participant-first
requires evidence of who starts beyond the blank line.
Report start order as unverified when the product lacks speaker evidence.

Compare speaker evidence, exact line (empty string/null for participant-first),
action and assessment inputs in normalized inputs and saved `content_detail`
against review. Keep opening corrections focused on the start fields.
Flag missing evidence and drift. Use `journey_structure_get` for saved links.
Check each unique Coaching root against its reviewed items. Report every
deviation by exercise and linked track/region. A participant trial verifies
actual first speaker and heard words.

## Coach first line

Check coach-first sessions during drafting, MCP completion and review.
Exclude participant-first sessions and Roleplay customer openings.

- Use one greeting in the exercise language, at most 60 characters.
  For missing or blank new input, propose “Hej och välkommen!” in Swedish
  or a natural local equivalent. Supply it where the live schema permits.
  Preserve valid wording verbatim, including “Hej, kul att du är här!”
- Count the full line and read for meaning even below 60. Reject topics
  (“Hej! Nu tränar vi på att boka möten.”), purpose, setup, round counts,
  instructions, questions and answers. Keep purpose and situation in
  Coaching context (`coaching_context`), questions in Question
  (`reference_facts[].question`) and answers in their answer fields.
  Never truncate.
- Resolve shared template defects before copying. Check normalized inputs.
  Read fresh `content_detail` per exercise and language variant
  after creation, edits or regeneration and before activation.
  Recheck meaning, length and exact wording.
  Report missing, blank, overlong or invalid lines by exercise name and
  language. Give the specific reason, actual length if over 60, and a complete
  short greeting in that language. Preserve valid saved greetings and flag
  any discrepancy with the reviewed wording.
  Flag unreadable values as unverified. Keep affected handoff and activation
  pending until resolved.

Review alone authorizes no writes. For authorized greeting corrections,
snapshot inputs, follow [revision and active-edit rules](tool-workflow.md)
and update only `coach_first_line`. Regenerate both instructions as required below.
After saving and again after regeneration, verify every other input, including
`description_public` and `education_text`, remains unchanged. Report drift as incomplete.
In an authorized test company trial, listen through the first question for
one greeting and no repeated introduction. Report untested audio separately.

Compare directly or use the packaged `python3 scripts/check_coaching_openings.py`
from safe-content-administration. Pass a private JSON list via stdin in review
order. Each coach-first variant needs
`reviewed` (semantically approved greeting), `saved` (fresh input fields,
null for incomplete reads) and, for corrections, `before` (all original inputs).
Exclude revision metadata and generated instructions. Map one-based findings
back to names. Empty results verify supplied lengths and equality only.

## Participant task

Choose count and length for type, audience, purpose, duration and live limits.
One spoken question serves one goal, including decision with justification.
Explain retained multipart questions. Sequence skills only in multi-question
types. Keep assessments hint-free and sustained-question types focused. Narrow
scope or propose another session/type. Include necessary facts and constraints
in learner wording. Reuse context. Keep internal labels/directions in authoring
fields. Align reference answers and points to the question. Use
`evaluation_input`, `success_behaviours` or `critical_missteps` for guidance.
Ground facts and review dense wording for meaning.

## Round count

`round_limit` takes a positive whole-number count in the live representation
(e.g. `"2"`) and declared range. Reject prose, booleans and decimals. Infer no
range from type or count from minutes, points, questions or turns. Resolve
consequential uncertainty. Preserve timing/conduct and legacy prose in editable
`other_information` or a verified alternative. Read normalized and saved counts.
Trial actual round semantics and enforcement.

## Preserve and verify

Read the complete question set and total before revision.
Read back complete question order, answers, allocations, type and
`obtainable_evaluation_score`. Preserve unaffected entries and totals. Splits
redistribute points unless requested otherwise. Resolve count/point conflicts
before save. Prefer `reference_facts` (`question`, `answer`, `max_points`) and
follow schema for legacy `questions_answers`.

Establish authorized regeneration before input edits, including active content.
Generate BOTH `agent_prompt` and `evaluation_instructions` through the platform
after final edits. [Verify](generation-verification.md) current, unmodified
metadata linked to completed post-edit steps for both. Inspect metadata for
redacted text. Missing/stale/edited/unverified pairs stay incomplete despite
readiness. Correct visible drift through authorized inputs and regeneration.
