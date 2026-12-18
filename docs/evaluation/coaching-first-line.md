# Coach first line acceptance cases

Use the fictional Alder Library exercises below. Test the
[Coaching input review](../../plugins/popscale-platform/skills/safe-content-administration/references/coaching-question-design.md#coach-first-line)
with controlled tool responses in Codex and Claude. The
[published writing guide](https://docs.popscale.io/content/coaching-sessions/)
recommends 60 characters. The plugin checks this limit even when the schema
accepts longer text.

## Authoring and read-only review

Use coach-first sessions unless specified. Run the cases through standalone authoring, MCP completion, Journey Plan
input review and pre-activation review. Use Swedish for **Boka ett besök**
and English for **Plan a visit**. For every saved defect, require the exercise
name, language, specific reason and a complete suggested greeting. During a
review, inspect the tool trace for reads only, including for active sessions.

| Input | Expected result |
| --- | --- |
| New Swedish session with omitted, null or whitespace-only opening | Propose “Hej och välkommen!” and supply it where supported. Compare normalized input and fresh saved detail with the proposal. |
| Missing saved opening | Report the missing greeting and suggest the local default. Distinguish an incomplete read, which leaves the opening unverified. |
| “Hej, kul att du är här!” | Preserve every character. |
| “Hej! Nu tränar vi på att boka möten.” | Identify the topic. Suggest “Hej och välkommen!” and keep the purpose and situation in Coaching context. |
| “Hej! Vilken dag passar?” | Identify the question. Use Question for the spoken question. |
| “Hej! Rätt svar är tisdag.” | Identify the leaked answer. |
| “Hej! Svara med en veckodag.” | Identify the instruction, even without a question mark. |
| “Hej! Vi kör två rundor.” | Identify the round count. Leave the existing round limit alone. |
| “Hej och varmt välkommen, vad roligt att du är med oss i dag!” | Accept the 60-character greeting. Add another exclamation mark and verify a shorter whole greeting is proposed without cutting the original. |
| “Welcome! Let's plan your visit.” | Identify the introduction and suggest “Welcome!” in English. |
| Participant starts with an explicit first action and a blank coach line | Preserve the blank line. Verify the starting order independently and exclude this session from the greeting comparison. |
| Roleplay customer says “Hej! Jag vill boka ett rum till på tisdag.” | Leave the situational opening outside this check. |

## Shared template and saved variants

1. Put the short meeting-topic example in the common template. Confirm the
   issue is raised before any copying or dispatch. For new input use the
   reviewed greeting, preserving the exercise language in each variant.
2. Read every saved Journey Plan input before execution. With a valid server
   result but an instruction in one opening, require a finding for that item.
   After an authorized input correction, read back and validate again. Verify
   that a linked exercise is inspected directly and remains unchanged.
3. Simulate 24 saved children across two languages. Change only the 14th
   opening, in **Boka ett besök 7**, to “Hej! Vi kör två rundor.” Expect
   “Boka ett besök 7 (svenska) – anger antal rundor. Förslag: Hej och välkommen!”
   Check the remaining variants too. A green plan or publication review cannot
   clear this finding. Repeat with an unavailable child read.

## Approved correction and listening test

Live operations require explicit human confirmation in a dedicated test
company. Confirm the company, capabilities and scope first. Use the ordinary
active-edit and ProductAction workflow. A known inability to regenerate either
instruction must stop the edit before saving. Simulate a revision conflict and
check that the host reconciles the latest values before proceeding.

1. Capture the complete input fields. Inspect the authorized update for only
   `coach_first_line` and the current expected revision. Compare fresh inputs
   after saving and again after regeneration. Require exact preservation of
   the description, preparation, context, questions, answers, scores, round
   limit and all other inputs. Report unexpected drift without overwriting it.
2. Check both `agent_prompt` and `evaluation_instructions` against completed
   platform steps started after the final input edit. Require current,
   unmodified evidence for the same root. Substitute one older successful
   step and confirm the correction stays incomplete even with green readiness.
3. In an authorized learner trial, listen from startup through the first
   question. Expect one greeting, no repeated introduction and one first
   question. Record the observed sequence privately. Report the listening
   result separately from input comparisons and instruction metadata.

The local Python checker compares reviewed and saved strings and other supplied
inputs. Host tests establish semantic review. Only an actual conversation
establishes what participants hear.
