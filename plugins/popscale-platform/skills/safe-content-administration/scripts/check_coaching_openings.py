"""Compare private Coaching readbacks with semantically reviewed greetings.

One row per expected variant, in review order. Only positions and findings
leave the checker. Language and meaning require separate review by the host.
"""

import json
import sys


FIELD = "coach_first_line"
PARTICIPANT_FIELDS = {"description_public", "education_text"}


def line_issue(line):
    if line is None or (isinstance(line, str) and not line.strip()):
        return "missing"
    if not isinstance(line, str):
        return "invalid_type"
    if len(line) > 60:
        return "over_60"
    return None


def other_inputs(fields):
    # Distinguish missing keys from nulls and booleans from numeric scores.
    return json.dumps({k: v for k, v in fields.items() if k != FIELD}, sort_keys=True)


def compare(rows):
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected a nonempty list of Coaching variants.")
    findings = []
    for position, row in enumerate(rows, 1):
        if not isinstance(row, dict) or line_issue(row.get("reviewed")):
            raise ValueError("Each variant needs a reviewed greeting.")
        saved = row.get("saved")
        issues = []
        if not isinstance(saved, dict):
            issues.append("unverified_readback")
        else:
            line = saved.get(FIELD)
            issue = line_issue(line)
            if issue:
                issues.append(issue)
            elif line != row["reviewed"]:
                issues.append("different_greeting")
            if "before" in row:
                before = row["before"]
                if not isinstance(before, dict) or not PARTICIPANT_FIELDS.issubset(before):
                    issues.append("unverified_baseline")
                elif other_inputs(before) != other_inputs(saved):
                    issues.append("other_inputs_changed")
        if issues:
            findings.append({"position": position, "issues": issues})
    return findings


def main():
    try:
        findings = compare(json.load(sys.stdin))
    except ValueError:
        print("Invalid Coaching comparison input.", file=sys.stderr)
        return 2
    print(json.dumps(findings))
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
