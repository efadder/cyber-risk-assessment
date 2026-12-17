"""What happens when an independent reviewer returns a fix?"""
from engine import evaluate
from run import ROOT, parse_input


def compare():
    data = parse_input((ROOT / "examples/input.json").read_bytes())
    events = data["events"][:3]
    for action, actor, evidence in [("reject", "qa", "Retest failed"),
                                    ("submit", "ops", "New fix"),
                                    ("verify", "qa", "Retest passed")]:
        events.append({"risk": "R1", "id": f"R1-{len(events)}", "date": "2026-05-04",
                       "actor": actor, "action": action, "evidence": evidence})
        row = evaluate(data | {"events": events})[0]
        yield action, row["evidence"], row["metrics"]["proof"], row["metrics"]["review"] or "Pending"


def table():
    lines = ["| Last action | State | Submitted evidence | Review evidence |", "|---|---|---|---|"]
    for row in compare():
        lines.append("| " + " | ".join(map(str, row)) + " |")
    return "\n".join(lines)


if __name__ == "__main__":
    print(table())
