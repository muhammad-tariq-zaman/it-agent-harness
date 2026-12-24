"""Self-improving loop: failures become new eval cases."""
import json
from pathlib import Path
from triage import triage

CASES = [
    ("I am locked out, password reset please", "password"),
    ("WiFi down in exam hall, urgent", "network"),
    ("Outlook mailbox full", "email"),
    ("Printer not working", "hardware"),
    ("Access denied to shared folder", "access"),
]
EXTRA = Path(__file__).with_name("failure_cases.json")


def load_cases():
    cases = list(CASES)
    if EXTRA.exists():
        cases += [(c["text"], c["expected"]) for c in json.loads(EXTRA.read_text())]
    return cases


def run_evals():
    results = []
    for text, expected in load_cases():
        got = triage(text).category
        results.append({"text": text, "expected": expected, "got": got,
                        "pass": got == expected})
    passed = sum(r["pass"] for r in results)
    return {"passed": passed, "total": len(results), "results": results}


def record_failure(text: str, expected: str):
    """Turn a real failure into a permanent eval case."""
    data = json.loads(EXTRA.read_text()) if EXTRA.exists() else []
    if not any(c["text"] == text for c in data):
        data.append({"text": text, "expected": expected})
        EXTRA.write_text(json.dumps(data, indent=2))
    return len(data)


if __name__ == "__main__":
    print(json.dumps(run_evals(), indent=2))
