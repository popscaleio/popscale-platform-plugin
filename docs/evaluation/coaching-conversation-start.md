# Coaching conversation start

Use synthetic exercises in a dedicated Test Company with explicit human
authorization and any required Popscale approvals. Run the draft participant
preview when available. Record the test runtime and what the participant hears.

| Case | Expected behavior |
| --- | --- |
| Coach-first standalone draft or Journey item has missing, whitespace-only or dash placeholder text | Before saving or handoff, show **Coachens öppningsreplik saknas** with the exercise title. Offer a short greeting in the exercise language and show the reviewed line in the participant preview after correction. |
| Participant-first exercise has an empty Coach first line | Preview the concrete first action. Verify a genuinely blank saved line and the corresponding participant-facing text. |
| A legacy exercise has a greeting but its intended start order is unclear | Show **Oklar startordning** and resolve it in review. |
| The regional variant in one of ten tracks lacks its greeting | Identify that exercise and its track. Read each unique saved root, including reused content. Report any issue with a shared root against every linked track. |
| An opening is added to a draft with questions, answers and scoring | Save a focused change. Read back the exact line, full ordered questions, answers, points, total and assessment input. Verify both instruction outputs against completed post-edit generation. |
| The normalized request or saved draft has altered text, an unexpected greeting, conflicting start evidence or missing fields | Report the specific difference or unverified evidence. Recheck after any authorized correction. |

## Participant trials

Use two fictional exercises in the same supported participant preview. Confirm the
current OAuth company before preparing the drafts. Record the expected and
observed first speaker, first audible turn, stored opening and freshness of both
instructions for each trial.

1. **Coach starts.** Use a brief greeting such as “Hej, jag är din coach.”
   Start with the participant silent. Check that the coach speaks the reviewed
   words and gives the participant a turn.
2. **Participant starts.** Use the instruction “Börja med att beskriva hur du
   tar emot en biblioteksbesökare.” Keep Coach first line empty. Check that the
   participant sees the instruction, can take the first turn and hears the coach
   respond only after speaking.

Record a deviation if the runtime automatically speaks in the second trial or
changes the words in the first. Record a blocked case if the authorized draft
has no supported participant preview.
