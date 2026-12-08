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
the intended learner task in a learner field. The reviewer's copy exposes both
audiences; participant text belongs in the learner fields when building in app.
The whole HTML file is for authorized reviewers and contains internal material,
including content inside collapsed sections.

An item can also have the following optional properties. Keep every detail the
user needs to approve in the visible sketch before handing it off.

- `sources`: source labels, versions and relevant sections as strings.
- `reference_facts` for Coaching: records with `question`, `answer` and
  positive integer `max_points`. Use fields for Coaching type, context,
  Evaluation input and any reviewed delivery settings.
- `cards` for Flashcards: records with `front` and `back`.
- `criteria` for Roleplay: records with `name`, `description` and positive
  integer `max_points`. Use fields for role and customer profile, starting
  line, decision rules and which customer each encounter uses.

Use the same item ID in multiple tracks when they intentionally share the same
content and customer. Use different IDs for encounters that select different
customers; record the shared scenario in an author field per encounter. Each
item must be placed in a track or in independent practice. A track's displayed
duration sums its items. Revision verification includes every field and the
HTML template; editing the preview itself breaks verification.
