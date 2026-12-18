import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SKILL = Path(__file__).resolve().parents[1] / "skills" / "journey-sketch"
SCRIPT = SKILL / "scripts" / "render_sketch.py"
spec = importlib.util.spec_from_file_location("render_sketch", SCRIPT)
sketch = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sketch)


def item(key, kind, minutes):
    result = {
        "id": key, "format": kind, "title": f"Exercise {key}", "minutes": minutes,
        "goal": "Help a visitor choose a library service.",
        "fields": [
            {"label": "Task", "text": "Ask when the visitor can come.", "audience": "learner"},
            {"label": "Other information", "text": "The example visit is on Monday.", "audience": "author"},
        ],
    }
    if kind in ("coaching_session", "roleplay"):
        result["participant_texts"] = {
            "description_public": "Help a library visitor plan their first visit.",
            "education_text": "Start with an open question about what they want to do.",
        }
    return result


def plan_fixture():
    intro = item("intro", "episode", 4)
    guide = item("guide", "coaching_session", 3)
    guide["coaching_start"] = {"first_speaker": "coach", "coach_first_line": "Hej, jag är din coach!"}
    guide["reference_facts"] = [
        {"question": "When does the library open?", "answer": "At ten.", "max_points": 5},
        {"question": "What could you ask first?", "answer": "When can you visit?", "max_points": 3},
    ]
    deck = item("deck", "flashcard_deck", 2)
    deck["cards"] = [{"front": "Who can borrow books?", "back": "Library card holders."}]
    roleplay = item("call", "roleplay", 5)
    roleplay["starting_line"] = "Could you help me arrange a visit?"
    roleplay["sources"] = ["Fictional facilitator notes"]
    roleplay["fields"].append({
        "label": "Decision rule", "text": "The visitor prefers a quiet hour.", "audience": "author",
    })
    roleplay["criteria"] = [
        {"name": "Opening", "description": "Asks when the visitor can come.", "max_points": 2},
    ]
    roleplay["test_dialogues"] = [{
        "title": "The visitor accepts after a useful suggestion",
        "turns": [
            {"speaker": "customer", "text": "Is the library quiet midweek?"},
            {"speaker": "learner", "text": "Would Tuesday at ten work for you?"},
        ],
        "expected_outcome": "The visitor accepts Tuesday.",
        "assessment": "Credit a concrete time that matches the visitor's need.",
    }]
    return {
        "schema_version": 1, "title": "Library welcome", "language": "sv-SE",
        "audience": "Reception team", "method_version": "journey-design/1.0",
        "goals": ["Show one suitable service."],
        "items": [intro, guide, deck, roleplay, item("extra", "roleplay", 8)],
        "tracks": [
            {"title": "Track North", "sections": [
                {"title": "Start", "item_ids": ["intro", "deck"]},
                {"title": "Practice", "item_ids": ["guide", "call"]},
            ]},
            {"title": "Track South", "sections": [
                {"title": "Start", "item_ids": ["intro", "deck"]},
                {"title": "Practice", "item_ids": ["call"]},
            ]},
        ],
        "optional_item_ids": ["extra"], "open_questions": ["Confirm pilot date."],
    }


class JourneySketchTests(unittest.TestCase):
    def setUp(self):
        self.template = sketch.TEMPLATE.read_text(encoding="utf-8")
        self.plan = plan_fixture()

    def test_renders_track_totals_shared_items_and_optional_practice(self):
        revision, html = sketch.render(self.plan, self.template)
        self.assertIn(revision, html)
        self.assertIn('data-track="0"><h2>Track North <span class="time">14 min', html)
        self.assertIn('data-track="1"><h2>Track South <span class="time">11 min', html)
        self.assertEqual(html.count("Episode · Gemensamt moment"), 2)
        self.assertIn('<td class="points">8</td></tr></tfoot>', html)
        self.assertIn("Library card holders.", html)
        self.assertEqual(html.count("Exercise extra"), 1)
        self.assertIn('<section class="optional"><h2>Frivillig träning</h2>', html)
        self.assertNotIn("$tracks", html)

    def test_data_is_html_escaped_and_local(self):
        payload = '</script><img src="https://invalid.example/">'
        self.plan["title"] = payload
        self.plan["items"][0]["fields"][0]["text"] = payload
        _, html = sketch.render(self.plan, self.template)
        self.assertNotIn(payload, html)
        self.assertIn("&lt;/script&gt;&lt;img", html)
        self.assertIn("default-src 'none'", html)
        self.assertEqual(html.count("<img"), 1)
        self.assertIn('<img class="wordmark" src="data:image/png;base64,', html)
        self.assertIn('url("data:font/woff2;base64,', html)
        self.assertIn('url("data:image/jpeg;base64,', html)
        self.assertNotIn('src="https://', html)

    def test_participant_document_excludes_internal_content_from_source(self):
        revision, review = sketch.render(self.plan, self.template)
        _, participant = sketch.render(self.plan, self.template, participant=True)
        for value in ("Deltagarvy", "Task", "Ask when the visitor can come.",
                      "Could you help me arrange a visit?", "Hej, jag är din coach!",
                      '<h4>Din uppgift</h4><p>Help a library visitor plan their first visit.',
                      '<summary>Förberedelse</summary>',
                      "Start with an open question about what they want to do."):
            self.assertIn(value, participant)
        self.assertIn("<h4>Scenario description</h4>", review)
        self.assertIn("<h4>Education text</h4>", review)
        hidden_values = [
            revision, "Show one suitable service.", "Confirm pilot date.", "Fictional facilitator notes",
            "The example visit is on Monday.", "The visitor prefers a quiet hour.",
            "At ten.", "Library card holders.", "Asks when the visitor can come.",
            "The visitor accepts after a useful suggestion", "Is the library quiet midweek?",
            "Would Tuesday at ten work for you?", "The visitor accepts Tuesday.",
            "Credit a concrete time that matches",
        ]
        for value in hidden_values:
            with self.subTest(value=value):
                self.assertNotIn(value, participant)
                self.assertIn(value, review)

    def test_missing_preparation_lists_one_exercise_and_all_its_tracks(self):
        roleplay = self.plan["items"][3]
        roleplay["participant_texts"]["education_text"] = " \n"
        _, review = sketch.render(self.plan, self.template)
        _, participant = sketch.render(self.plan, self.template, participant=True)
        self.assertIn(
            "<strong>Förberedelsetext saknas</strong> · Exercise call · Track North, Track South",
            review,
        )
        self.assertEqual(review.count("Förberedelsetext saknas"), 1)
        self.assertNotIn("Förberedelsetext saknas", participant)
        self.assertEqual(participant.count('<summary>Förberedelse</summary>'), 2)

    def test_omission_is_reviewed_without_leaking_reason_to_participant(self):
        standalone = self.plan["items"][-1]
        standalone["fields"] = []
        standalone["participant_texts"].update(
            education_text=None, education_text_omission_reason="Pilot tests unaided discovery."
        )
        rev, review = sketch.render(self.plan, self.template)
        _, participant = sketch.render(self.plan, self.template, participant=True)
        self.assertIn(
            "Förberedelsetext har avsiktligt utelämnats</strong> · Exercise extra · Frivillig träning",
            review,
        )
        self.assertIn("Pilot tests unaided discovery.", review)
        self.assertNotIn("Pilot tests unaided discovery.", participant)
        self.assertNotIn("avsiktligt utelämnats", participant)
        standalone["participant_texts"]["education_text"] = "Ask one question at a time."
        changed, review = sketch.render(self.plan, self.template)
        self.assertIn("Både förberedelsetext och skäl för utelämning finns", review)
        self.assertNotEqual(rev, changed)

    def test_flags_placeholders_and_normalized_repeat(self):
        coaching = self.plan["items"][1]["participant_texts"]
        coaching.update(description_public="Hjälp en besökare.", education_text="HJÄLP en   besökare!")
        self.plan["items"][3]["participant_texts"]["description_public"] = "[Fyll i beskrivningen]"
        self.plan["items"][-1]["participant_texts"]["education_text"] = "{{ tips }}"
        _, review = sketch.render(self.plan, self.template)
        for finding in (
            "Förberedelsetexten upprepar beskrivningen</strong> · Exercise guide · Track North",
            "Scenariobeskrivningen innehåller en platshållare</strong> · Exercise call",
            "Förberedelsetexten innehåller en platshållare</strong> · Exercise extra",
        ):
            self.assertIn(finding, review)

    def test_legacy_fields_still_render_without_typed_participant_texts(self):
        coaching = self.plan["items"][1]
        coaching.pop("participant_texts")
        coaching["fields"].append({
            "label": "Scenario description", "text": "Help a visitor.", "audience": "learner",
        })
        _, review = sketch.render(self.plan, self.template)
        _, participant = sketch.render(self.plan, self.template, participant=True)
        self.assertIn("Förberedelsetext saknas</strong> · Exercise guide", review)
        self.assertNotIn("Scenariobeskrivning saknas", review)
        self.assertIn("Ask when the visitor can come.", participant)
        self.assertEqual(participant.count("<h4>Din uppgift</h4><p>Help a visitor."), 1)

    def test_checker_requires_both_fresh_saved_texts(self):
        with tempfile.TemporaryDirectory() as tmp:
            reviewed_path = Path(tmp) / "reviewed.json"
            saved_path = Path(tmp) / "saved.json"
            reviewed = dict(self.plan["items"][1]["participant_texts"])

            def check(saved=None):
                reviewed_path.write_text(json.dumps(reviewed), encoding="utf-8")
                args = [sys.executable, str(SCRIPT), "check-participant-texts", str(reviewed_path)]
                if saved is not None:
                    saved_path.write_text(json.dumps(saved), encoding="utf-8")
                    args += ["--saved", str(saved_path)]
                return subprocess.run(args, capture_output=True, text=True, check=False)

            self.assertEqual(check(reviewed).returncode, 0)
            for field in ("description_public", "education_text"):
                with self.subTest(field=field):
                    drift = check({**reviewed, field: "Changed after review."})
                    self.assertEqual(drift.returncode, 1)
                    self.assertFalse(json.loads(drift.stdout)["saved_matches"][field])
                    self.assertEqual(check({k: v for k, v in reviewed.items() if k != field}).returncode, 1)
            reviewed["education_text"] = ""
            self.assertEqual(json.loads(check().stdout)["findings"], {"education_text": "preparation_missing"})
            self.assertEqual(check().returncode, 1)
            reviewed["education_text_omission_reason"] = "User chose independent practice."
            saved = {"description_public": reviewed["description_public"], "education_text": None}
            self.assertEqual(check(saved).returncode, 0)
            self.assertEqual(check({**saved, "education_text": "Unexpected preparation."}).returncode, 1)

    def test_participant_first_keeps_empty_coach_line_and_shows_action(self):
        guide = self.plan["items"][1]
        original_revision, _ = sketch.render(self.plan, self.template)
        questions = copy.deepcopy(guide["reference_facts"])
        instruction = "Börja med att berätta hur du tar emot en besökare."
        guide["coaching_start"] = {
            "first_speaker": "participant", "coach_first_line": "",
            "participant_instruction": instruction,
        }
        revision, review = sketch.render(self.plan, self.template)
        _, participant = sketch.render(self.plan, self.template, participant=True)
        self.assertNotEqual(revision, original_revision)
        self.assertEqual(guide["reference_facts"], questions)
        self.assertIn('<h4>Vem börjar?</h4><p>Deltagaren</p>', review)
        self.assertIn(f'<h4>Så börjar du</h4><p>{instruction}</p>', participant)
        self.assertNotIn("Coachens öppningsreplik", participant)
        self.assertNotIn("Samtalsstarter att granska", review)
        self.assertIn('<td class="points">8</td></tr></tfoot>', review)

    def test_missing_and_conflicting_coaching_starts_are_distinct(self):
        cases = (
            ({"first_speaker": "coach"}, "Coachens öppningsreplik saknas"),
            ({"first_speaker": "coach", "coach_first_line": None}, "Coachens öppningsreplik saknas"),
            ({"first_speaker": "coach", "coach_first_line": " \t– "}, "Coachens öppningsreplik saknas"),
            ({"first_speaker": "coach", "coach_first_line": "TBD"}, "Coachens öppningsreplik saknas"),
            ({}, "Oklar startordning"),
            ({"coach_first_line": "Hej!"}, "Oklar startordning"),
            ({"first_speaker": "participant"}, "Instruktion för deltagarens start saknas"),
            ({"first_speaker": "participant", "coach_first_line": "Hej!"},
             "Den granskade texten stämmer inte med vem som börjar"),
        )
        for start, message in cases:
            with self.subTest(start=start):
                self.plan["items"][1]["coaching_start"] = start
                _, review = sketch.render(self.plan, self.template)
                _, participant = sketch.render(self.plan, self.template, participant=True)
                self.assertIn(f"Exercise guide (Track North) · {message}", review)
                self.assertNotIn(message, participant)
                self.assertNotIn("Hej!", participant)

    def test_identifies_regional_variant_and_lists_all_tracks_for_shared_start(self):
        self.plan["tracks"] = []
        for index in range(10):
            regional = item(f"region-{index}", "coaching_session", 2)
            regional["title"] = f"Library orientation {index}"
            regional["language"] = "fi-FI"
            regional["coaching_start"] = {
                "first_speaker": "coach",
                "coach_first_line": "–" if index == 6 else "Hei, tervetuloa!",
            }
            self.plan["items"].append(regional)
            self.plan["tracks"].append({
                "title": f"Region {index}",
                "sections": [{"title": "Practice", "item_ids": [
                    "intro", "guide", "deck", "call", regional["id"],
                ]}],
            })
        _, review = sketch.render(self.plan, self.template)
        self.assertEqual(review.count("Coachens öppningsreplik saknas"), 1)
        self.assertIn("Library orientation 6 (Region 6) · Coachens öppningsreplik saknas", review)
        self.assertIn("Hei, olen valmentajasi.", review)
        _, participant = sketch.render(self.plan, self.template, participant=True)
        self.assertIn('<p lang="fi-FI">Hei, tervetuloa!</p>', participant)
        self.assertNotIn("Hei, olen valmentajasi.", participant)
        del self.plan["items"][1]["coaching_start"]
        _, review = sketch.render(self.plan, self.template)
        self.assertEqual(review.count("Oklar startordning"), 1)
        tracks = ", ".join(f"Region {index}" for index in range(10))
        self.assertIn(f"Exercise guide ({tracks}) · Oklar startordning", review)

    def test_test_dialogues_affect_revision_and_validate_roles(self):
        revision, review = sketch.render(self.plan, self.template)
        self.assertIn("Föreslagna provsamtal", review)
        self.assertIn("Förväntad kundreaktion", review)
        self.assertIn("Vad som bedöms", review)
        roleplay = self.plan["items"][3]
        dialogue = roleplay["test_dialogues"][0]
        dialogue["expected_outcome"] = "The visitor wants to think."
        self.assertNotEqual(revision, sketch.render(self.plan, self.template)[0])
        dialogue["turns"][0]["speaker"] = "observer"
        with self.assertRaisesRegex(ValueError, "Dialogue speakers"):
            sketch.render(self.plan, self.template)
        self.plan["items"][0]["starting_line"] = "A stray line."
        with self.assertRaisesRegex(ValueError, "belong to Roleplay"):
            sketch.render(self.plan, self.template)

    def test_scenario_matrix_links_to_each_profile_once(self):
        practice = self.plan["items"][-1]
        roleplay = self.plan["items"][-2]
        first = {
            "title": "The visitor with a library card",
            "situation": "The visitor has never used a self-service kiosk.",
            "objection": "I usually borrow at the desk.",
            "practice_focus": "Explain how to check out a book.",
            "difficulty": "easy",
            "profile": "The visitor wants staff nearby for the first attempt.",
        }
        second = {
            "title": "The visitor looking for an archived newspaper",
            "situation": "The visitor has an incomplete publication date.",
            "objection": "I already tried the main catalog.",
            "practice_focus": "Clarify the date range and demonstrate an archive search.",
            "difficulty": "hard",
        }
        roleplay["scenarios"] = [first]
        practice["scenarios"] = [second]
        revision, review = sketch.render(self.plan, self.template)
        _, participant = sketch.render(self.plan, self.template, participant=True)
        for index, scenario in enumerate((first, second), 1):
            anchor = f"scenario-{index}"
            self.assertEqual(review.count(f'<a href="#{anchor}" data-scenario-link>'), 1)
            self.assertEqual(review.count(f'<details id="{anchor}"'), 1)
            for key, value in scenario.items():
                if key != "difficulty":
                    self.assertIn(value, review)
                    self.assertNotIn(value, participant)
        for label in ("Situation", "Invändning", "Träningsfokus", "Svårighetsgrad", "Lätt", "Svår"):
            self.assertIn(label, review)
        self.assertNotIn('<section class="matrix"', participant)
        second["difficulty"] = "medium"
        self.assertNotEqual(revision, sketch.render(self.plan, self.template)[0])
        self.assertEqual(participant, sketch.render(self.plan, self.template, participant=True)[1])
        second["difficulty"] = "unspecified"
        with self.assertRaisesRegex(ValueError, "Scenario difficulty"):
            sketch.render(self.plan, self.template)

    def test_rejects_duplicate_and_unplaced_items(self):
        self.plan["tracks"][0]["sections"][1]["item_ids"] += ["intro"]
        with self.assertRaisesRegex(ValueError, "distinct"):
            sketch.render(self.plan, self.template)
        self.plan = plan_fixture()
        self.plan["optional_item_ids"] = []
        with self.assertRaisesRegex(ValueError, "Place each item"):
            sketch.render(self.plan, self.template)

    def test_revision_binds_fields_and_template_but_not_json_whitespace(self):
        old, _ = sketch.render(self.plan, self.template)
        reordered = json.loads(json.dumps(self.plan, sort_keys=True))
        self.assertEqual(old, sketch.render(reordered, self.template)[0])
        changed = copy.deepcopy(self.plan)
        changed["items"][1]["reference_facts"][0]["answer"] = "At eleven."
        self.assertNotEqual(old, sketch.render(changed, self.template)[0])
        self.assertNotEqual(old, sketch.render(self.plan, self.template + "\n")[0])

    def test_cli_rejects_unreviewed_revisions_and_changed_html(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan_path = Path(tmp) / "plan.json"
            preview = Path(tmp) / "preview.html"
            plan_path.write_text(json.dumps(self.plan), encoding="utf-8")

            def command(action, *params, target=preview):
                return subprocess.run([sys.executable, str(SCRIPT), action, str(plan_path), str(target), *params],
                                      capture_output=True, text=True, check=False)

            result = command("render")
            self.assertEqual(result.returncode, 0, result.stderr)
            revision = result.stdout.strip()
            self.assertEqual(command("verify", revision).returncode, 0)
            self.assertNotEqual(command("verify", "approved").returncode, 0)
            participant = Path(tmp) / "participant.html"
            self.assertEqual(command("render-participant", target=participant).returncode, 0)
            self.assertNotEqual(command("verify", revision, target=participant).returncode, 0)
            preview.write_bytes(preview.read_bytes() + b"\n")
            self.assertNotEqual(command("verify", revision).returncode, 0)

            guide = self.plan["items"][1]
            guide["coaching_start"]["coach_first_line"] = "–"
            plan_path.write_text(json.dumps(self.plan), encoding="utf-8")
            result = command("render")
            self.assertEqual(result.returncode, 0, result.stderr)
            blocked = command("verify", result.stdout.strip())
            self.assertNotEqual(blocked.returncode, 0)
            self.assertIn("Exercise guide (Track North) · Coachens öppningsreplik saknas", blocked.stderr)

            guide["coaching_start"] = {
                "first_speaker": "participant", "participant_instruction": "Säg hej först.",
            }
            plan_path.write_text(json.dumps(self.plan), encoding="utf-8")
            result = command("render")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(command("verify", result.stdout.strip()).returncode, 0)


if __name__ == "__main__":
    unittest.main()
