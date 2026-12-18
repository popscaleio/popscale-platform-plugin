"""Synthetic Coaching inputs. The host reviews meaning before comparison."""

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest


SKILLS = Path(__file__).resolve().parents[1] / "skills"
CONTENT = SKILLS / "safe-content-administration"
SCRIPT = CONTENT / "scripts" / "check_coaching_openings.py"
spec = importlib.util.spec_from_file_location("check_coaching_openings", SCRIPT)
openings = importlib.util.module_from_spec(spec)
spec.loader.exec_module(openings)

DEFAULT = "Hej och välkommen!"
CUSTOM = "Hej, kul att du är här!"
TOPIC = "Hej! Nu tränar vi på att boka möten."


def variant(reviewed=DEFAULT):
    return {"reviewed": reviewed, "saved": {"coach_first_line": reviewed}}


class CoachingOpeningTests(unittest.TestCase):
    def test_exact_readback_preserves_custom_greetings_and_inclusive_limit(self):
        boundary = "Hej och varmt välkommen, vad roligt att du är med oss i dag!"
        self.assertEqual(len(boundary), 60)
        rows = [variant(line) for line in (DEFAULT, CUSTOM, boundary, "Hello and welcome!")]
        self.assertEqual(openings.compare(rows), [])
        rows[2]["saved"]["coach_first_line"] += "!"
        self.assertEqual(openings.compare(rows), [{"position": 3, "issues": ["over_60"]}])

    def test_missing_blank_and_unreadable_are_distinct(self):
        for saved, reason in (({}, "missing"), ({"coach_first_line": None}, "missing"),
                              ({"coach_first_line": "  "}, "missing"),
                              ({"coach_first_line": 1}, "invalid_type"),
                              (None, "unverified_readback")):
            with self.subTest(saved=saved):
                row = {"reviewed": DEFAULT, "saved": saved}
                self.assertEqual(openings.compare([row]), [{"position": 1, "issues": [reason]}])

    def test_one_short_deviation_among_language_variants(self):
        rows = [variant(CUSTOM if i % 2 else "Welcome!") for i in range(24)]
        for line in (TOPIC, "Är du redo?", "Svaret är tisdag.", "Svara kort.",
                     "Vi kör två rundor.", DEFAULT):
            with self.subTest(line=line):
                self.assertLess(len(line), 60)
                rows[13]["saved"]["coach_first_line"] = line
                self.assertEqual(openings.compare(rows),
                                 [{"position": 14, "issues": ["different_greeting"]}])

    def test_correction_compares_all_other_inputs_including_nested_values(self):
        before = {"coach_first_line": TOPIC, "description_public": "Planera ett möte.",
                  "education_text": "Tänk på din kalender.", "round_limit": "2",
                  "reference_facts": [{"question": "Vilken dag?", "answer": "Tisdag", "max_points": 1}]}
        row = {"reviewed": DEFAULT, "before": before, "saved": dict(before, coach_first_line=DEFAULT)}
        self.assertEqual(openings.compare([row]), [])
        for key in before.keys() - {"coach_first_line"}:
            with self.subTest(key=key):
                changed = json.loads(json.dumps(row))
                if key == "reference_facts":
                    changed["saved"][key][0]["max_points"] = True
                else:
                    del changed["saved"][key]
                self.assertEqual(openings.compare([changed])[0]["issues"], ["other_inputs_changed"])
        row["before"] = {"coach_first_line": TOPIC}
        self.assertEqual(openings.compare([row])[0]["issues"], ["unverified_baseline"])

    def test_multiple_findings_do_not_hide_later_variants(self):
        baseline = {"description_public": "Boka ett besök.", "education_text": None}
        rows = [variant(), variant(CUSTOM), variant("Welcome!")]
        rows[0].update(before=baseline, saved=dict(baseline, education_text="Ändrad text"))
        rows[2]["saved"] = None
        self.assertEqual(openings.compare(rows), [
            {"position": 1, "issues": ["missing", "other_inputs_changed"]},
            {"position": 3, "issues": ["unverified_readback"]},
        ])

    def test_cli_reports_positions_without_echoing_input(self):
        for payload, code in (([variant()], 0), ([{"reviewed": CUSTOM, "saved": {}}], 1),
                              ([], 2), ([variant(" ")], 2), ([variant("A" * 61)], 2)):
            with self.subTest(payload=payload):
                run = subprocess.run([sys.executable, str(SCRIPT)], input=json.dumps(payload),
                                     capture_output=True, text=True)
                self.assertEqual(run.returncode, code)
                for greeting in (DEFAULT, CUSTOM):
                    self.assertNotIn(greeting, run.stdout + run.stderr)

    def test_semantic_review_is_shared_by_authoring_and_activation_paths(self):
        guide = CONTENT / "references/coaching-question-design.md"
        text = guide.read_text(encoding="utf-8")
        section = " ".join(text.split("## Coach first line\n", 1)[1].split("\n## ")[0].split())
        for requirement in (DEFAULT, CUSTOM, TOPIC, "60 characters", "Never truncate",
                            "coach-first", "Exclude participant-first sessions", "Roleplay customer openings",
                            "round counts", "instructions", "questions", "answers",
                            "before copying", "content_detail", "before activation",
                            "description_public", "education_text", "no writes", SCRIPT.name):
            self.assertIn(requirement, section)
        for path in (CONTENT / "SKILL.md", CONTENT / "references/standalone-generation.md",
                     CONTENT / "references/tool-workflow.md",
                     SKILLS / "safe-journey-creation/SKILL.md",
                     SKILLS / "safe-journey-creation/references/publication.md",
                     SKILLS / "journey-sketch/references/plan-format.md"):
            with self.subTest(path=path):
                self.assertIn(guide.name, path.read_text(encoding="utf-8"))
