#!/usr/bin/env python3
"""Render and verify a local Journey review artifact using the standard library."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import unicodedata
from base64 import b64encode
from html import escape
from pathlib import Path
from string import Template

ASSETS = Path(__file__).resolve().parents[1] / "assets"
TEMPLATE = ASSETS / "sketch.html"
FORMATS = {
    "episode": "Episode",
    "flashcard_deck": "Flashcards",
    "coaching_session": "Coaching",
    "roleplay": "Roleplay",
    "challenge": "Challenge",
}
TABLES = {
    "reference_facts": ("coaching_session", ("question", "answer", "max_points")),
    "cards": ("flashcard_deck", ("front", "back")),
    "criteria": ("roleplay", ("name", "description", "max_points")),
}
SCENARIO_COLUMNS = ("title", "situation", "objection", "practice_focus", "difficulty")
DIFFICULTIES = ("easy", "medium", "hard")
PARTICIPANT_FORMATS = ("coaching_session", "roleplay")
PARTICIPANT_FIELDS = {
    "description_public": "Scenario description",
    "education_text": "Education text",
}
LEGACY_PARTICIPANT_FIELDS = {
    "scenario description": "description_public",
    "scenariobeskrivning": "description_public",
    "education text": "education_text",
    "förberedelsetext": "education_text",
}
OMISSION_REASON = "education_text_omission_reason"
PLACEHOLDER = re.compile(
    r"\{\{[^}]*\}\}|\[(?:insert|enter|add|fyll i|lägg till)\b[^\]]*\]"
    r"|\b(?:todo|tbd|lorem ipsum)\b",
    re.IGNORECASE,
)
COACH_GREETINGS = {
    "da": "Hej, jeg er din coach.",
    "en": "Hi, I'm your coach.",
    "fi": "Hei, olen valmentajasi.",
    "nb": "Hei, jeg er coachen din.",
    "nn": "Hei, eg er trenaren din.",
    "no": "Hei, jeg er coachen din.",
    "sv": "Hej, jag är din coach.",
}
LABELS = {
    "en": {
        "review_label": "Reviewer view", "revision": "Revision", "skip_link": "Skip to content",
        "audience_label": "Audience",
        "method_label": "Design guide", "goals": "Learning goals",
        "open_questions": "Open questions", "picker": "Choose a track",
        "optional": "Independent practice", "shared": "Shared item",
        "learner": "Learner", "author": "Author", "sources": "Sources",
        "reference_facts": "Questions and answers", "cards": "Cards",
        "criteria": "Assessment criteria", "question": "Question", "answer": "Answer",
        "front": "Front", "back": "Back", "name": "Criterion",
        "description": "Description", "max_points": "Max points", "total": "Total",
        "participant_preview": "Participant preview", "starting_line": "Customer’s opening line",
        "participant_task": "Your task", "preparation": "Preparation",
        "participant_review": "Participant text review",
        "description_missing": "Scenario description is missing",
        "preparation_missing": "Preparation text is missing",
        "description_placeholder": "Scenario description contains a placeholder",
        "preparation_placeholder": "Preparation text contains a placeholder",
        "preparation_repeated": "Preparation text repeats the description",
        "preparation_omitted": "Preparation text intentionally omitted",
        "preparation_conflict": "Preparation text and an omission reason are both present",
        "coaching_start_issues": "Coaching conversation starts to review", "first_speaker": "Who starts?",
        "coach": "Coach", "participant": "Participant", "unclear": "Unclear",
        "coach_first_line": "Coach’s opening line", "participant_instruction": "How to start",
        "missing_line": "Coach’s opening line is missing", "unclear_order": "Unclear starting order",
        "missing_instruction": "Participant’s starting instruction is missing",
        "conflicting_start": "The reviewed text conflicts with who starts",
        "suggested_line": "Suggested greeting", "suggest_in_language": "Suggest a short greeting in {language}.",
        "test_dialogues": "Proposed test dialogues", "customer": "Customer",
        "expected_outcome": "Expected customer reaction", "assessment": "What to assess",
        "scenario_matrix": "Scenario matrix", "title": "Scenario", "situation": "Situation",
        "objection": "Objection", "practice_focus": "Practice focus", "difficulty": "Difficulty",
        "profile": "Customer profile", "easy": "Easy", "medium": "Medium", "hard": "Hard",
    },
    "sv": {
        "review_label": "Granskarvy", "revision": "Version", "skip_link": "Hoppa till innehållet",
        "audience_label": "Målgrupp",
        "method_label": "Designguide", "goals": "Lärandemål",
        "open_questions": "Öppna frågor", "picker": "Välj spår",
        "optional": "Frivillig träning", "shared": "Gemensamt moment",
        "learner": "Deltagare", "author": "Författare", "sources": "Källor",
        "reference_facts": "Frågor och facit", "cards": "Kort",
        "criteria": "Bedömningskriterier", "question": "Fråga", "answer": "Facit",
        "front": "Framsida", "back": "Baksida", "name": "Kriterium",
        "description": "Beskrivning", "max_points": "Maxpoäng", "total": "Totalt",
        "participant_preview": "Deltagarvy", "starting_line": "Kundens öppningsreplik",
        "participant_task": "Din uppgift", "preparation": "Förberedelse",
        "participant_review": "Granskning av deltagartexter",
        "description_missing": "Scenariobeskrivning saknas",
        "preparation_missing": "Förberedelsetext saknas",
        "description_placeholder": "Scenariobeskrivningen innehåller en platshållare",
        "preparation_placeholder": "Förberedelsetexten innehåller en platshållare",
        "preparation_repeated": "Förberedelsetexten upprepar beskrivningen",
        "preparation_omitted": "Förberedelsetext har avsiktligt utelämnats",
        "preparation_conflict": "Både förberedelsetext och skäl för utelämning finns",
        "coaching_start_issues": "Samtalsstarter att granska i Coaching", "first_speaker": "Vem börjar?",
        "coach": "Coachen", "participant": "Deltagaren", "unclear": "Oklart",
        "coach_first_line": "Coachens öppningsreplik", "participant_instruction": "Så börjar du",
        "missing_line": "Coachens öppningsreplik saknas", "unclear_order": "Oklar startordning",
        "missing_instruction": "Instruktion för deltagarens start saknas",
        "conflicting_start": "Den granskade texten stämmer inte med vem som börjar",
        "suggested_line": "Föreslagen hälsning", "suggest_in_language": "Föreslå en kort hälsning på {language}.",
        "test_dialogues": "Föreslagna provsamtal", "customer": "Kund",
        "expected_outcome": "Förväntad kundreaktion", "assessment": "Vad som bedöms",
        "scenario_matrix": "Scenariomatris", "title": "Scenario", "situation": "Situation",
        "objection": "Invändning", "practice_focus": "Träningsfokus", "difficulty": "Svårighetsgrad",
        "profile": "Kundprofil", "easy": "Lätt", "medium": "Medel", "hard": "Svår",
    },
}


def object_fields(value, required, optional=()):
    if not isinstance(value, dict) or set(required) - value.keys() or value.keys() - set(required) - set(optional):
        raise ValueError(f"Expected fields {', '.join(required)} and optional {', '.join(optional) or 'none'}")


def text(value):
    if not isinstance(value, str) or not value.strip() or "\x00" in value:
        raise ValueError("Text fields must be nonempty strings")
    return escape(value)


def entries(value, allow_empty=False):
    if not isinstance(value, list) or not (value or allow_empty):
        raise ValueError("Expected an array" if allow_empty else "Expected a nonempty array")
    return value


def positive_integer(value):
    if type(value) is not int or value < 1:
        raise ValueError("Minutes and points must be positive whole numbers")
    return value


def validate_participant_texts(values, *, saved=False):
    optional = () if saved else (*PARTICIPANT_FIELDS, OMISSION_REASON)
    object_fields(values, PARTICIPANT_FIELDS if saved else (), optional)
    for value in values.values():
        if value is not None and (not isinstance(value, str) or "\x00" in value):
            raise ValueError("Participant texts must be plain strings or null")


def review_words(value):
    normalized = unicodedata.normalize("NFKC", value or "").casefold()
    return " ".join(re.findall(r"[^\W_]+", normalized))


def legacy_participant_field(field):
    if field["audience"] == "learner":
        return LEGACY_PARTICIPANT_FIELDS.get(review_words(field["label"]))
    return None


def item_participant_texts(item):
    if "participant_texts" in item:
        return item["participant_texts"]
    values = {}
    for field in PARTICIPANT_FIELDS:
        candidates = [entry["text"] for entry in item["fields"] if legacy_participant_field(entry) == field]
        if len(candidates) == 1:
            values[field] = candidates[0]
    return values


def is_placeholder(value):
    return (
        review_words(value) in {"", "na", "n a", "tbc", "pending", "fyll i här",
                                "insert text here", "kommer senare", "to be added",
                                "placeholder", "platshållare", "scenario description",
                                "education text", "scenariobeskrivning", "förberedelsetext"}
        or PLACEHOLDER.search(value) is not None
    )


def participant_text_status(values):
    findings = {}
    for field, kind in (("description_public", "description"), ("education_text", "preparation")):
        value = values.get(field) or ""
        if not value.strip():
            findings[field] = f"{kind}_missing"
        elif is_placeholder(value):
            findings[field] = f"{kind}_placeholder"
    reason = (values.get(OMISSION_REASON) or "").strip()
    if reason and not is_placeholder(reason):
        findings["education_text"] = (
            "preparation_omitted" if findings.get("education_text") == "preparation_missing"
            else "preparation_conflict"
        )
    if not findings and review_words(values["description_public"]) == review_words(values["education_text"]):
        findings["education_text"] = "preparation_repeated"
    return findings


def compare_saved_texts(reviewed, saved):
    validate_participant_texts(saved, saved=True)
    status = {}
    for field in PARTICIPANT_FIELDS:
        expected = (reviewed.get(field) or "").replace("\r\n", "\n")
        observed = (saved[field] or "").replace("\r\n", "\n")
        status[field] = expected == observed or (not expected.strip() and not observed.strip())
    return status


def meaningful_start_text(value):
    return bool(value) and value.strip().casefold() not in {"tbd", "todo", "n/a"} and any(
        character.isalnum() for character in value
    )


def coaching_start_issue(start):
    speaker = start.get("first_speaker")
    line = meaningful_start_text(start.get("coach_first_line"))
    instruction = meaningful_start_text(start.get("participant_instruction"))
    if speaker not in ("coach", "participant"):
        return "unclear_order"
    if speaker == "coach" and not line:
        return "missing_line"
    if (speaker == "participant" and line) or (speaker == "coach" and instruction):
        return "conflicting_start"
    if speaker == "participant" and not instruction:
        return "missing_instruction"
    return None


def coaching_start_issues(plan, labels):
    tracks_by_item = {}
    for track in plan["tracks"]:
        for section in track["sections"]:
            for item_id in section["item_ids"]:
                tracks_by_item.setdefault(item_id, []).append(track["title"])

    messages = []
    for item in plan["items"]:
        if item["format"] != "coaching_session":
            continue
        issue = coaching_start_issue(item.get("coaching_start", {}))
        if not issue:
            continue
        locations = ", ".join(tracks_by_item.get(item["id"], ())) or labels["optional"]
        message = f'{item["title"]} ({locations}) · {labels[issue]}'
        if issue == "missing_line":
            language = item.get("language", plan["language"])
            greeting = COACH_GREETINGS.get(language.lower().split("-")[0])
            suggestion = (f'{labels["suggested_line"]} ”{greeting}”' if greeting else
                          labels["suggest_in_language"].format(language=language))
            message += f". {suggestion}"
        messages.append(message)
    return messages


def validate(plan):
    object_fields(plan, ("schema_version", "title", "language", "audience", "method_version",
                         "goals", "items", "tracks"), ("optional_item_ids", "open_questions"))
    if type(plan["schema_version"]) is not int or plan["schema_version"] != 1:
        raise ValueError("Unsupported plan schema version")
    for key in ("title", "language", "audience", "method_version"):
        text(plan[key])
    for value in entries(plan["goals"]) + entries(plan.get("open_questions", []), True):
        text(value)
    items = {}
    for item in entries(plan["items"]):
        object_fields(item, ("id", "format", "title", "minutes", "goal", "fields"),
                      ("sources", "language", "coaching_start", "starting_line",
                       "test_dialogues", "scenarios", "participant_texts", *TABLES))
        item_id = item["id"]
        text(item_id)
        if item_id in items:
            raise ValueError("Item IDs must be unique")
        if not isinstance(item["format"], str) or item["format"] not in FORMATS:
            raise ValueError("Unsupported item format")
        text(item["title"])
        text(item["goal"])
        positive_integer(item["minutes"])
        if "participant_texts" in item:
            if item["format"] not in PARTICIPANT_FORMATS:
                raise ValueError("Participant texts belong to Coaching or Roleplay")
            validate_participant_texts(item["participant_texts"])
        for field in entries(item["fields"], "participant_texts" in item):
            object_fields(field, ("label", "text", "audience"))
            text(field["label"])
            text(field["text"])
            if field["audience"] not in ("learner", "author"):
                raise ValueError("Field audience must be learner or author")
        for source in entries(item.get("sources", []), True):
            text(source)
        if "language" in item:
            text(item["language"])
        if "coaching_start" in item:
            if item["format"] != "coaching_session":
                raise ValueError("coaching_start belongs to Coaching")
            start = item["coaching_start"]
            object_fields(start, (), ("first_speaker", "coach_first_line", "participant_instruction"))
            for value in start.values():
                if value is not None and (not isinstance(value, str) or "\x00" in value):
                    raise ValueError("Coaching start fields must be strings or null")
        if {"starting_line", "test_dialogues", "scenarios"} & item.keys() and item["format"] != "roleplay":
            raise ValueError("Opening lines, test dialogues and scenarios belong to Roleplay")
        if "starting_line" in item:
            text(item["starting_line"])
        for dialogue in entries(item.get("test_dialogues", []), True):
            object_fields(dialogue, ("title", "turns", "expected_outcome", "assessment"))
            for key in ("title", "expected_outcome", "assessment"):
                text(dialogue[key])
            for turn in entries(dialogue["turns"]):
                object_fields(turn, ("speaker", "text"))
                if turn["speaker"] not in ("customer", "learner"):
                    raise ValueError("Dialogue speakers must be customer or learner")
                text(turn["text"])
        for scenario in entries(item.get("scenarios", []), True):
            object_fields(scenario, SCENARIO_COLUMNS, ("profile",))
            for value in scenario.values():
                text(value)
            if scenario["difficulty"] not in DIFFICULTIES:
                raise ValueError("Scenario difficulty must be easy, medium or hard")
        for key, (kind, columns) in TABLES.items():
            if key not in item:
                continue
            if item["format"] != kind:
                raise ValueError(f"{key} belongs to {kind}")
            for row in entries(item[key]):
                object_fields(row, columns)
                for column in columns:
                    (positive_integer if column == "max_points" else text)(row[column])
        items[item_id] = item

    tracks = []
    used = set()
    track_titles = set()
    for track in entries(plan["tracks"]):
        object_fields(track, ("title", "sections"))
        title = text(track["title"])
        if title in track_titles:
            raise ValueError("Track titles must be unique")
        track_titles.add(title)
        item_ids = []
        for section in entries(track["sections"]):
            object_fields(section, ("title", "item_ids"))
            text(section["title"])
            item_ids.extend(entries(section["item_ids"]))
        for item_id in item_ids:
            text(item_id)
        if len(set(item_ids)) != len(item_ids) or set(item_ids) - items.keys():
            raise ValueError("Each track must reference distinct, defined items")
        tracks.append(set(item_ids))
        used.update(item_ids)

    optional = entries(plan.get("optional_item_ids", []), True)
    for item_id in optional:
        text(item_id)
    if len(set(optional)) != len(optional) or set(optional) & used or used | set(optional) != items.keys():
        raise ValueError("Place each item in a track or in independent practice")
    shared = {item_id for item_id in used if len(tracks) > 1 and all(item_id in track for track in tracks)}
    return items, shared


def list_html(values):
    return "<ul>" + "".join(f"<li>{text(value)}</li>" for value in values) + "</ul>"


def table_html(key, rows, labels):
    columns = TABLES[key][1]
    headings = "".join(f'<th scope="col">{labels[column]}</th>' for column in columns)
    body = []
    for row in rows:
        cells = [
            f'<td class="points">{row[column]}</td>' if column == "max_points"
            else f"<td>{text(row[column])}</td>"
            for column in columns
        ]
        body.append(f"<tr>{''.join(cells)}</tr>")
    footer = ""
    if "max_points" in columns:
        points = sum(row["max_points"] for row in rows)
        footer = (f'<tfoot><tr><th scope="row" colspan="{len(columns) - 1}">{labels["total"]}</th>'
                  f'<td class="points">{points}</td></tr></tfoot>')
    return (f'<div class="field"><h4>{labels[key]}</h4><div class="table"><table>'
            f"<thead><tr>{headings}</tr></thead><tbody>{''.join(body)}</tbody>{footer}</table></div></div>")


def dialogues_html(dialogues, labels):
    examples = []
    for dialogue in dialogues:
        turns = "".join(
            f'<dt>{labels[turn["speaker"]]}</dt><dd>{text(turn["text"])}</dd>'
            for turn in dialogue["turns"]
        )
        examples.append(
            f'<details class="dialogue"><summary>{text(dialogue["title"])}</summary>'
            f'<div class="body"><dl class="transcript">{turns}</dl>'
            f'<p><strong>{labels["expected_outcome"]}</strong> {text(dialogue["expected_outcome"])}</p>'
            f'<p><strong>{labels["assessment"]}</strong> {text(dialogue["assessment"])}</p></div></details>'
        )
    return f'<section class="field"><h4>{labels["test_dialogues"]}</h4>{"".join(examples)}</section>'


def scenario_matrix_html(items, labels):
    rows = []
    profiles = []
    for item in items.values():
        for scenario in item.get("scenarios", ()):
            anchor = f"scenario-{len(rows) + 1}"
            title = text(scenario["title"])
            values = [text(scenario[key]) for key in SCENARIO_COLUMNS[1:-1]]
            values.append(labels[scenario["difficulty"]])
            cells = "".join(f"<td>{value}</td>" for value in values)
            rows.append(
                f'<tr><th scope="row"><a href="#{anchor}" data-scenario-link>{title}</a></th>{cells}</tr>'
            )
            facts = "".join(
                f"<dt>{labels[key]}</dt><dd>{value}</dd>"
                for key, value in zip(SCENARIO_COLUMNS[1:], values)
            )
            profile = (f'<h4>{labels["profile"]}</h4><p class="profile">{text(scenario["profile"])}</p>'
                       if "profile" in scenario else "")
            profiles.append(
                f'<details id="{anchor}" class="scenario-profile" tabindex="-1"><summary>{title}</summary>'
                f'<div class="body"><h3>{text(item["title"])}</h3>'
                f'<dl class="transcript">{facts}</dl>{profile}</div></details>'
            )
    if not rows:
        return ""
    headings = "".join(f'<th scope="col">{labels[key]}</th>' for key in SCENARIO_COLUMNS)
    return (
        f'<section class="matrix" id="scenario-matrix" aria-labelledby="scenario-heading">'
        f'<h2 id="scenario-heading">{labels["scenario_matrix"]}</h2>'
        f'<div class="table scenario-table" role="region" aria-labelledby="scenario-heading" tabindex="0">'
        f'<table><thead><tr>{headings}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>'
        f'{"".join(profiles)}</section>'
    )


def participant_texts_html(values, labels, *, participant):
    if participant:
        description = values.get("description_public") or ""
        education = values.get("education_text") or ""
        task = (f'<div class="field"><h4>{labels["participant_task"]}</h4><p>{text(description)}</p></div>'
                if description.strip() else "")
        preparation = (
            f'<details class="field preparation"><summary>{labels["preparation"]}</summary>'
            f'<div class="body"><p>{text(education)}</p></div></details>' if education.strip() else ""
        )
        return task + preparation

    fields = []
    for field, label in PARTICIPANT_FIELDS.items():
        value = values.get(field) or ""
        body = f"<p>{text(value)}</p>" if value.strip() else ""
        if field == "education_text" and (values.get(OMISSION_REASON) or "").strip():
            body += f"<p>{text(values[OMISSION_REASON])}</p>"
        fields.append(f'<div class="field"><h4>{label}</h4>{body}</div>')
    return "".join(fields)


def participant_review_html(plan, items, findings, labels):
    if not findings:
        return ""
    placements = {item_id: [] for item_id in findings}
    for track in plan["tracks"]:
        for section in track["sections"]:
            for item_id in section["item_ids"]:
                if item_id in placements:
                    placements[item_id].append(text(track["title"]))
    rows = []
    for item_id, statuses in findings.items():
        tracks = ", ".join(placements[item_id]) or labels["optional"]
        messages = " · ".join(labels[status] for status in statuses.values())
        rows.append(
            f'<li><strong>{messages}</strong> · {text(items[item_id]["title"])} · {tracks}</li>'
        )
    return (
        f'<section class="overview"><h2>{labels["participant_review"]}</h2><ul>'
        f'{"".join(rows)}</ul></section>'
    )


def coaching_start_html(item, labels, participant):
    start = item.get("coaching_start", {})
    if participant and coaching_start_issue(start):
        return ""
    speaker = start.get("first_speaker")
    fields = ""
    if not participant:
        who = labels[speaker] if speaker in ("coach", "participant") else labels["unclear"]
        fields = f'<div class="field"><h4>{labels["first_speaker"]}</h4><p>{who}</p></div>'
    for key in ("coach_first_line", "participant_instruction"):
        value = start.get(key)
        if meaningful_start_text(value):
            language = f' lang="{text(item["language"])}"' if "language" in item else ""
            fields += f'<div class="field"><h4>{labels[key]}</h4><p{language}>{text(value)}</p></div>'
    return fields


def item_html(item, shared, labels, *, participant=False):
    badge = f' · {labels["shared"]}' if item["id"] in shared else ""
    is_conversation = item["format"] in PARTICIPANT_FORMATS
    participant_texts = item_participant_texts(item) if is_conversation else {}
    generic_fields = []
    for field in item["fields"]:
        legacy = legacy_participant_field(field) if is_conversation else None
        if legacy and (participant or ("participant_texts" not in item and legacy in participant_texts)):
            continue
        if not participant or field["audience"] == "learner":
            generic_fields.append(field)
    fields = "".join(
        f'<div class="field"><h4>{text(field["label"])} <span>· {labels[field["audience"]]}</span></h4>'
        f'<p>{text(field["text"])}</p></div>' for field in generic_fields
    )
    if is_conversation:
        fields = participant_texts_html(participant_texts, labels, participant=participant) + fields
    if "starting_line" in item:
        fields += (f'<div class="field"><h4>{labels["starting_line"]}</h4>'
                   f'<p>{text(item["starting_line"])}</p></div>')
    if item["format"] == "coaching_session":
        fields = coaching_start_html(item, labels, participant) + fields
    if not participant:
        tables = "".join(table_html(key, item[key], labels) for key in TABLES if key in item)
        sources = f'<h4>{labels["sources"]}</h4>{list_html(item["sources"])}' if item.get("sources") else ""
        trials = dialogues_html(item["test_dialogues"], labels) if item.get("test_dialogues") else ""
        fields = f'<p>{text(item["goal"])}</p>{fields}{tables}{sources}{trials}'
    heading = (f'<span class="format">{FORMATS[item["format"]]}{badge}</span>'
               f'<span class="exercise-title">{text(item["title"])}</span>'
               f'<span class="time">{item["minutes"]} min</span>')
    if not fields:
        return f'<p class="exercise">{heading}</p>'
    return (
        f'<details class="exercise-row"><summary>{heading}</summary><div class="body">{fields}</div></details>'
    )


def data_url(filename, media_type):
    encoded = b64encode((ASSETS / filename).read_bytes()).decode("ascii")
    return f"data:{media_type};base64,{encoded}"


def render(plan, template, *, participant=False):
    items, shared = validate(plan)
    labels = LABELS.get(plan["language"].lower().split("-")[0], LABELS["en"])
    template = Template(template).safe_substitute(
        inter_font=data_url("inter.woff2", "font/woff2"),
        font_license=(ASSETS / "inter-OFL.txt").read_text(encoding="utf-8"),
        cover_image=data_url("popscale-background-light.jpg", "image/jpeg"),
        wordmark=data_url("popscale-wordmark-purple.png", "image/png"),
    )
    snapshot = json.dumps(plan, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)
    revision = hashlib.sha256((template + "\0" + snapshot).encode("utf-8")).hexdigest()
    overview = metadata = matrix = revision_note = ""
    view_label = labels["participant_preview"]
    if not participant:
        view_label = labels["review_label"]
        revision_note = f'<p class="revision">{labels["revision"]} <code>{revision}</code></p>'
        metadata = (f'<p><strong>{labels["audience_label"]}</strong> {text(plan["audience"])}</p>'
                    f'<p><strong>{labels["method_label"]}</strong> {text(plan["method_version"])}</p>')
        overview = f'<section class="overview"><h2>{labels["goals"]}</h2>{list_html(plan["goals"])}'
        if plan.get("open_questions"):
            overview += f'<h2>{labels["open_questions"]}</h2>{list_html(plan["open_questions"])}'
        issues = coaching_start_issues(plan, labels)
        if issues:
            overview += f'<h2>{labels["coaching_start_issues"]}</h2>{list_html(issues)}'
        matrix = scenario_matrix_html(items, labels)
        if matrix:
            overview += f'<p><a href="#scenario-matrix">{labels["scenario_matrix"]}</a></p>'
        overview += "</section>"
        findings = {}
        for item_id, item in items.items():
            if item["format"] in PARTICIPANT_FORMATS:
                status = participant_text_status(item_participant_texts(item))
                if status:
                    findings[item_id] = status
        overview += participant_review_html(plan, items, findings, labels)
    controls = ""
    if len(plan["tracks"]) > 1:
        options = "".join(f'<option value="{i}">{text(track["title"])}</option>'
                          for i, track in enumerate(plan["tracks"]))
        controls = (f'<div class="controls" hidden><label for="track-picker">{labels["picker"]}</label>'
                    f'<select id="track-picker">{options}</select></div>')

    tracks = []
    for index, track in enumerate(plan["tracks"]):
        sections = []
        total = 0
        for section in track["sections"]:
            section_items = [items[item_id] for item_id in section["item_ids"]]
            minutes = sum(item["minutes"] for item in section_items)
            total += minutes
            body = "".join(item_html(item, shared, labels, participant=participant) for item in section_items)
            sections.append(f'<section class="section"><h3>{text(section["title"])} '
                            f'<span class="time">{minutes} min</span></h3>{body}</section>')
        tracks.append(f'<section class="track" data-track="{index}"><h2>{text(track["title"])} '
                      f'<span class="time">{total} min</span></h2>{"".join(sections)}</section>')
    optional = ""
    if plan.get("optional_item_ids"):
        body = "".join(item_html(items[item_id], shared, labels, participant=participant)
                       for item_id in plan["optional_item_ids"])
        optional = f'<section class="optional"><h2>{labels["optional"]}</h2>{body}</section>'

    html = Template(template).substitute(
        language=text(plan["language"]), title=text(plan["title"]), view_label=view_label,
        revision_note=revision_note, skip_link=labels["skip_link"],
        metadata=metadata, overview=overview, controls=controls, tracks="".join(tracks), optional=optional,
        matrix=matrix,
    )
    return revision, html


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    check = commands.add_parser("check-participant-texts")
    check.add_argument("reviewed", type=Path)
    check.add_argument("--saved", type=Path)
    for name in ("render", "render-participant", "verify"):
        command = commands.add_parser(name)
        command.add_argument("plan", type=Path)
        command.add_argument("preview", type=Path)
        if name == "verify":
            command.add_argument("approved_version")
    args = parser.parse_args()
    try:
        if args.command == "check-participant-texts":
            reviewed = json.loads(args.reviewed.read_text(encoding="utf-8"))
            validate_participant_texts(reviewed)
            findings = participant_text_status(reviewed)
            matches = None
            if args.saved is not None:
                saved = json.loads(args.saved.read_text(encoding="utf-8"))
                matches = compare_saved_texts(reviewed, saved)
            print(json.dumps({"findings": findings, "saved_matches": matches}))
            return int(
                any(status != "preparation_omitted" for status in findings.values())
                or (matches is not None and not all(matches.values()))
            )
        if args.plan.resolve() == args.preview.resolve():
            raise ValueError("Choose different paths for the plan and the preview")
        plan = json.loads(args.plan.read_text(encoding="utf-8"))
        participant = args.command == "render-participant"
        revision, html = render(plan, TEMPLATE.read_text(encoding="utf-8"), participant=participant)
        output = html.encode("utf-8")
        if args.command == "verify":
            if args.approved_version != revision or args.preview.read_bytes() != output:
                raise ValueError("The plan or reviewer preview differs from the approved version")
            labels = LABELS.get(plan["language"].lower().split("-")[0], LABELS["en"])
            issues = coaching_start_issues(plan, labels)
            if issues:
                raise ValueError("\n".join(issues))
        else:
            args.preview.write_bytes(output)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    if not participant:
        print(revision)


if __name__ == "__main__":
    raise SystemExit(main())
