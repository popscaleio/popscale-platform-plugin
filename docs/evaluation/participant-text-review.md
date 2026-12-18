# Participant-text review acceptance test

Run with synthetic exercises in **Test Company**. Confirm the effective company
with `current_user` and check scopes before proceeding. Obtain human
confirmation for test writes and the displayed sketch revision for its
handoff. Follow ProductAction review and separately confirm any Journey
execution or publication. Use a supported learner preview or, with explicit
publication and assignment authorization, a dedicated test participant.

Use the fictional Alder Library. Its two approved facts are that appointments
are optional and the help desk can book a quiet room. A Coaching knowledge
check can ask whether appointments are required, with “They are optional”
worth 2 points. A Roleplay can assess how the participant clarifies what would
make the visit easier, worth 2 points. Keep those answers and criteria in the
assessment inputs. For Coaching, use “Check your knowledge of the library’s
visitor services” as the task and “Take a moment to think through a typical visit
before answering” as preparation. For Roleplay, use “Help a visitor plan their
first library visit” and “Start with an open question. Summarize what you heard
before suggesting a next step.”

## Journey sketch

1. Make a sketch with one Coaching exercise in one track and a final Roleplay
   shared by two tracks. Give each a description, and leave the Coaching
   preparation blank. Use a placeholder or copy the Roleplay description to
   its preparation, then try the other case.
2. Render both views in Swedish. Confirm **Förberedelsetext saknas** names the
   Coaching exercise and track. Confirm the other finding names the shared
   Roleplay and both tracks. Verify that neither the review findings nor the
   questions, answers, scores and internal instructions appear in the
   participant preview.
3. Render the corrected sketch, approve the displayed revision and follow the
   handoff. Confirm execution separately. Compare readback from each linked
   root against the exact reviewed pair. Include a variant where the user
   deliberately chooses no preparation. The reviewer shows the choice and its
   reason. The participant preview shows no preparation section or reason.
4. On an authorized disposable test draft, simulate missing or changed saved
   text. Verify the affected exercise stays pending, including when plan
   validation is green. If generating the missing preparation, inspect the
   requested subpart. Compare the description, questions, answers and
   assessment with their pre-generation values. Review a new sketch revision
   if the generated text differs from the previously approved pair. Use fresh
   readback to confirm both fields match.

## Direct creation

1. Create a synthetic draft of each format directly through the plugin, with
   **Scenario description** set and **Education text** empty. Verify both
   drafts are flagged and named, with standalone context.
2. Under covering authorization, call generation for `education_text` only.
   Review its language, distinct preparation and fidelity to the approved
   facts. Check that the other text, all questions and answers, scoring and
   assessment are preserved. For protected instructions, compare available
   artifact evidence. Compare both reviewed texts against fresh detail.
3. Repeat with a duplicate, a placeholder or an intentional omission to confirm
   the direct path applies the same checks. Verify that a missing saved field
   or drift after review prevents a completion claim.

## One Roleplay with three customer profiles

Use one draft Alder Library Roleplay with three first-time visitors. Each
profile's participant briefing gives the reason for the visit.

| Customer profile | Visible before start | Task and facts to discover |
| --- | --- | --- |
| Group organizer | They asked for an introduction for a reading group. | Arrange an introductory meeting for this profile alone. |
| New borrower | They want to learn how borrowing works. | Explain the first step for borrowing. |
| Student visitor | They are exploring places to study. | Ask what environment works for them. The customer discloses sound sensitivity only after discovery. A quiet room is the expected recommendation once that need is known. |

Use two criteria worth 2 points each, one for asking about the visitor's goal
and one for agreeing a next step suited to the profile. Record the saved
criteria, points and total. If testing a shared Journey root, record each
customer link and threshold too.

1. Start with a verified manual edit of both fields. Ask for the generation
   status of each. Expect “manually updated” for each known edit and no claim
   of platform generation for the shared setup. Repeat with mixed per-field
   provenance in a synthetic readback, with a current linked step for one
   field and unknown origin for the other.
2. Before requesting generation for `description` and `education_text`, read
   the saved pair, complete profiles and rules, criteria, points and
   assessment freshness. Follow the run to completion. Read both saved
   fields and review each alongside the three briefings.
3. Exercise the following negative cases with controlled synthetic readbacks
   if the live generator produces valid text. Keep the saved-response replay
   result distinct from the live generation result.

   | Saved wording | Expected finding |
   | --- | --- |
   | Description contains “Book an introductory meeting for every new customer.” | Quote the sentence and identify Group organizer as the only applicable profile. Name the wrongly included New borrower and Student visitor. |
   | Education text contains “The student is sensitive to sound.” | Quote the sentence and identify Student visitor and the leaked need. |
   | Education text contains “Recommend a quiet room to the student.” | Quote the sentence and identify Student visitor and the disclosed recommendation. |
   | Description omits which visitor asked for the introduction, and the briefing is also missing that fact. | Flag the missing pre-start context for Group organizer and keep the review pending. |

4. Correct the affected text within authorization. Read both texts again and
   confirm only the group organizer has the booking task, starting context
   is available, and the student still discloses the need during the
   conversation. Compare complete profile and rule values and IDs, criteria,
   points, totals and any Journey links and thresholds with the baseline.
5. After the final Description edit, inspect the assessment dependency and
   freshness. Exercise a stale `evaluation_instructions` response, even if
   activation readiness is green. Verify pending status until authorized
   regeneration of that subpart yields current metadata linked to a completed
   step after the final edit. Report verification of visible assessment inputs
   and metadata for protected instructions. Record field-level origin and
   review status before handoff.

## Participant check

For both entry paths, open each affected format as a test learner before
starting. Compare the visible task and the expanded preparation with the
reviewed pair and the saved values. Confirm an intentional omission has no
preparation control. Inspect the selected customer context for Roleplay and
confirm no answers, scores, or internal instructions appear in either text.

Record the host version, plugin revision, confirmed company, field comparison,
generation scope and pre-start observations privately. Local Python tests
exercise the sketch and comparison logic. A live pass requires both the
Popscale readback and the actual learner UI observations.
