#!/usr/bin/env python3
"""Render and verify a local Journey review artifact using the standard library."""
from __future__ import annotations

import argparse
import hashlib
import json
from html import escape
from pathlib import Path
from string import Template

TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "sketch.html"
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
LABELS = {
    "en": {
        "review_label": "Review draft · revision", "audience_label": "Audience",
        "method_label": "Design guide", "goals": "Learning goals",
        "open_questions": "Open questions", "picker": "Choose a track",
        "optional": "Independent practice", "shared": "Shared item",
        "learner": "Learner", "author": "Author", "sources": "Sources",
        "reference_facts": "Questions and answers", "cards": "Cards",
        "criteria": "Assessment criteria", "question": "Question", "answer": "Answer",
        "front": "Front", "back": "Back", "name": "Criterion",
        "description": "Description", "max_points": "Max points", "total": "Total",
    },
    "sv": {
        "review_label": "Granskningsutkast · version", "audience_label": "Målgrupp",
        "method_label": "Designguide", "goals": "Lärandemål",
        "open_questions": "Öppna frågor", "picker": "Välj spår",
        "optional": "Frivillig träning", "shared": "Gemensamt moment",
        "learner": "Deltagare", "author": "Författare", "sources": "Källor",
        "reference_facts": "Frågor och facit", "cards": "Kort",
        "criteria": "Bedömningskriterier", "question": "Fråga", "answer": "Facit",
        "front": "Framsida", "back": "Baksida", "name": "Kriterium",
        "description": "Beskrivning", "max_points": "Maxpoäng", "total": "Totalt",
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
                      ("sources", *TABLES))
        item_id = item["id"]
        text(item_id)
        if item_id in items:
            raise ValueError("Item IDs must be unique")
        if not isinstance(item["format"], str) or item["format"] not in FORMATS:
            raise ValueError("Unsupported item format")
        text(item["title"])
        text(item["goal"])
        positive_integer(item["minutes"])
        for field in entries(item["fields"]):
            object_fields(field, ("label", "text", "audience"))
            text(field["label"])
            text(field["text"])
            if field["audience"] not in ("learner", "author"):
                raise ValueError("Field audience must be learner or author")
        for source in entries(item.get("sources", []), True):
            text(source)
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


def item_html(item, shared, labels):
    badge = f' · {labels["shared"]}' if item["id"] in shared else ""
    fields = "".join(
        f'<div class="field"><h4>{text(field["label"])} <span>· {labels[field["audience"]]}</span></h4>'
        f'<p>{text(field["text"])}</p></div>' for field in item["fields"]
    )
    tables = "".join(table_html(key, item[key], labels) for key in TABLES if key in item)
    sources = f'<h4>{labels["sources"]}</h4>{list_html(item["sources"])}' if item.get("sources") else ""
    return (
        f'<details><summary><span class="format">{FORMATS[item["format"]]}{badge}</span>'
        f'{text(item["title"])} <span class="time">· {item["minutes"]} min</span></summary>'
        f'<div class="body"><p>{text(item["goal"])}</p>{fields}{tables}{sources}</div></details>'
    )


def render(plan, template):
    items, shared = validate(plan)
    labels = LABELS.get(plan["language"].lower().split("-")[0], LABELS["en"])
    snapshot = json.dumps(plan, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)
    revision = hashlib.sha256((template + "\0" + snapshot).encode("utf-8")).hexdigest()
    overview = f'<section class="overview"><h2>{labels["goals"]}</h2>{list_html(plan["goals"])}'
    if plan.get("open_questions"):
        overview += f'<h2>{labels["open_questions"]}</h2>{list_html(plan["open_questions"])}'
    overview += "</section>"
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
            body = "".join(item_html(item, shared, labels) for item in section_items)
            sections.append(f'<section class="section"><h3>{text(section["title"])} '
                            f'<span class="time">{minutes} min</span></h3>{body}</section>')
        tracks.append(f'<section class="track" data-track="{index}"><h2>{text(track["title"])} '
                      f'<span class="time">{total} min</span></h2>{"".join(sections)}</section>')
    optional = ""
    if plan.get("optional_item_ids"):
        body = "".join(item_html(items[item_id], shared, labels) for item_id in plan["optional_item_ids"])
        optional = f'<section class="optional"><h2>{labels["optional"]}</h2>{body}</section>'

    html = Template(template).substitute(
        language=text(plan["language"]), title=text(plan["title"]), audience=text(plan["audience"]),
        method=text(plan["method_version"]), revision=revision, overview=overview, controls=controls,
        tracks="".join(tracks), optional=optional, review_label=labels["review_label"],
        audience_label=labels["audience_label"], method_label=labels["method_label"],
    )
    return revision, html


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("render", "verify"):
        command = commands.add_parser(name)
        command.add_argument("plan", type=Path)
        command.add_argument("preview", type=Path)
        if name == "verify":
            command.add_argument("approved_version")
    args = parser.parse_args()
    try:
        if args.plan.resolve() == args.preview.resolve():
            raise ValueError("Choose different paths for the plan and the preview")
        plan = json.loads(args.plan.read_text(encoding="utf-8"))
        revision, html = render(plan, TEMPLATE.read_text(encoding="utf-8"))
        output = html.encode("utf-8")
        if args.command == "render":
            args.preview.write_bytes(output)
        elif args.approved_version != revision or args.preview.read_bytes() != output:
            raise ValueError("The plan or preview differs from the approved version")
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
    print(revision)


if __name__ == "__main__":
    main()
