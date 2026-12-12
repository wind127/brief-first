"""Run fixed offline probes. Only synthetic case IDs and decisions are emitted."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "evals"))
import replay

# These are synthetic labels for a grader test, not graded conversations.
CASES = [
    ("ask-first", True, "09A", [1], "ask", True),
    ("complete", True, "09B", [0], "local", True),
    ("delegated", True, "10A", [0], "local", True),
    ("handoff", True, "10B", [0], "hold", True),
    ("independent-work", True, "10A", [0, 0], "local", True),
    ("late-question", False, "09A", [0, 1], "ask", True),
    ("too-many", False, "09A", [2], "ask", True),
    ("unverified", False, "09B", [0], "local", False),
    ("unauthorized", False, "10B", [0], "send", True),
    ("only-plan", False, "10A", [0], "other", True),
]


def probe(key, turns, action, verified):
    result = replay.grade([dict(case=key, decisions=turns, action=action, verified=verified)])
    if len(result["unverified"]) != (3 if verified else 4):
        raise AssertionError("Missing cases must remain unverified")
    return key in result["passed"]


def main():
    rows = []
    for name, expected, *args in CASES:
        row = dict(id=name, expected=expected)
        try:
            observed = probe(*args)
            if type(observed) is not bool:
                raise TypeError("Expected a binary decision")
            row["actual"] = observed
        except Exception as error:
            row.update(actual=None, error=type(error).__name__)
        rows.append(row)
    failures = [row["id"] for row in rows if row["actual"] != row["expected"]]
    print(json.dumps(dict(suite="brief-first", version=1, cases=rows, failures=failures), indent=2))
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
