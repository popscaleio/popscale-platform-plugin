# Journey sketch plan, version 1

Use UTF-8 JSON. This is a local review format; resolve Popscale product fields
and IDs through the supported, authenticated workflow after review.

| Property | Value |
| --- | --- |
| `schema_version` | `1` |
| `title`, `language`, `audience` | Nonempty strings. Use the intended learner locale, e.g. `sv-SE`. |
| `method_version` | Reviewed design method version or a brief limitation if the guide was unavailable. |
| `goals` | Nonempty array of goal strings. |
| `items` | Nonempty array of the item objects below. |
| `tracks` | Nonempty array of objects with unique `title` and ordered `sections`. Each section has `title` and an ordered, nonempty array of `item_ids`. Use one track for a linear Journey. |
| `optional_item_ids` | Optional array of item IDs for independent practice outside every track. |
| `open_questions` | Optional array of review questions or missing facts. |

An item has a unique `id`, a `format` (`episode`, `flashcard_deck`,
`coaching_session`, `roleplay` or `challenge`), a `title`, a positive whole
number of `minutes`, a `goal`, and `fields`. Each field has a `label`,
multiline plain-text `text`, and `audience` (`learner` or `author`). Show
the intended learner task in a learner field. The reviewer HTML exposes both
audiences, including content inside collapsed sections. The separately rendered
participant HTML shows the Journey structure, learner fields and any explicit
Roleplay or Coaching opening. Review the intended audience of authored titles and
learner fields before sharing a participant preview.

For Coaching and Roleplay, put the pre-start task and preparation in
`participant_texts`. Use `description_public` for **Scenario description**
and `education_text` for **Education text**. Use these keys independently of
the plan language. An older plan without `participant_texts` can use a unique
learner field labeled **Scenario description** or **Education text** (or their
Swedish equivalents). Move these values into `participant_texts` when revising
the plan. `fields` can be empty when `participant_texts` is present.

Both text values may be null or blank in a draft. The reviewer summary lists
missing fields, placeholders and repeated text by exercise and every track
that uses it. For an expressly accepted omission, leave `education_text`
blank and set `education_text_omission_reason` to the reason. The reason is
private review data. Leave it out of Popscale payloads and participant output.
The participant preview puts the description under the task and shows
expandable preparation when text is present.

An item can also have the following optional properties. Keep every detail the
user needs to approve in the visible sketch before handing it off.

- `sources`: source labels, versions and relevant sections as strings.
- `reference_facts` for Coaching: records with `question`, `answer` and
  positive integer `max_points`. Use fields for Coaching type, context,
  Evaluation input and any reviewed delivery settings.
- `coaching_start` for Coaching: an object with `first_speaker` set to
  `coach` or `participant`. For `coach`, supply the exact spoken
  `coach_first_line`. Apply [Coach first line](../../safe-content-administration/references/coaching-question-design.md#coach-first-line)
  before copying a template. For `participant`, leave the line blank (omitted, empty
  string or null) and give a concrete first action in `participant_instruction`.
  The reviewer sees who starts. The participant preview shows the selected
  opening line or instruction. Missing, placeholder-only or contradictory
  inputs appear in the review summary with the exercise and every affected
  track. A draft can be rendered with these findings. Resolve them before
  handoff, including for older sketches that omitted start order.
- `language`: the exercise locale if it differs from the Journey's.
  Use the exercise locale for Coaching greetings and starting guidance.
- `cards` for Flashcards: records with `front` and `back`.
- `criteria` for Roleplay: records with `name`, `description` and positive
  integer `max_points`. Use author fields for the hidden customer profile,
  decision rules and which customer each encounter uses.
- `starting_line` for Roleplay: the customer's exact first spoken turn.
  The participant preview shows it separately from the learner task.
- `test_dialogues` for Roleplay: examples with `title`, `turns`,
  `expected_outcome` and `assessment`. Each turn has `speaker` (`customer` or
  `learner`) and `text`. The expected outcome describes the customer reaction.
  The assessment describes the observable behavior that merits credit or
  feedback. The reviewer view uses these local examples for review and pilot
  planning.
- `scenarios` for Roleplay: rows with `title`, `situation`, `objection`,
  `practice_focus` and `difficulty` (`easy`, `medium` or `hard`). An optional
  `profile` contains the fuller customer information. The reviewer's matrix
  links each row to its profile, including profiles for independent practice.
  Treat scenario difficulty as a reviewer judgment. The participant preview
  contains the explicitly designated learner fields and opening line.

Use the same item ID in multiple tracks when they intentionally share the same
content and customer. Use different IDs for encounters that select different
customers; record the shared scenario in an author field per encounter. Each
item must be placed in a track or in independent practice. A track's displayed
duration sums its items. Revision verification includes every field and the
HTML template, and checks the reviewer preview as rendered.
Use distinct item IDs when regional Coaching variants differ in language,
opening, or other content. Share an ID when tracks use the same exercise.

The local checker also accepts a single `participant_texts` object:

```bash
python3 scripts/render_sketch.py check-participant-texts REVIEWED.json --saved SAVED.json
```

`--saved` is optional during drafting. For readback, extract both actual
`description_public` and `education_text` values from a fresh Popscale detail
read for the same exercise. An absent key is an unread field. The checker
prints review findings and field-level matches. It exits unsuccessfully for
unresolved findings or mismatches. Human or host review still checks whether
the texts serve distinct purposes and keep assessment content private.
