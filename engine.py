"""Rebuild a risk register from an ordered, append-only event export."""
from datetime import date
from report import decision

TRANSITIONS = {
    "new": {"open": "open"},
    "open": {"assign": "assigned", "accept": "accepted"},
    "assigned": {"submit": "verification", "accept": "accepted"},
    "verification": {"verify": "closed", "reject": "assigned"},
    "closed": {"reopen": "open"},
    "accepted": {"reopen": "open"},
}


def identity(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Missing identity")
    return value.strip().casefold()


def evaluate(data):
    if not isinstance(data["reviewers"], list):
        raise ValueError("Expected a list of independent reviewers")
    reviewers = {identity(name) for name in data["reviewers"]}
    today = date.fromisoformat(data["as_of"])
    cases, seen = {}, set()
    for event in data["events"]:
        key, action, actor = event["risk"], event["action"], identity(event["actor"])
        if event["id"] in seen or not event["id"].strip() or not key.strip():
            raise ValueError("Duplicate event or missing event or risk ID")
        if key != key.strip() or event["id"] != event["id"].strip():
            raise ValueError("Use canonical event and risk IDs")
        seen.add(event["id"])
        case = cases.setdefault(key, dict(state="new", history=[], last=date.min))
        stamp = date.fromisoformat(event["date"])
        if not case["last"] <= stamp <= today or action not in TRANSITIONS[case["state"]]:
            raise ValueError("Invalid transition or date")
        if action in ("open", "reopen"):
            case.update(owner=identity(event["owner"]), due=date.fromisoformat(event["due"]),
                        service=event["service"], proof=None, review=None)
            if case["due"] < stamp:
                raise ValueError("Review date precedes opening date")
        if action == "assign":
            case["owner"] = identity(event["owner"])
        if action == "submit":
            if actor != case["owner"] or not event["evidence"].strip():
                raise ValueError("Owner evidence required")
            case["proof"] = event["evidence"]
            case["review"] = None  # Prior rejection belongs to the previous submission.
        if action in ("verify", "reject", "accept"):
            if actor == case["owner"] or actor not in reviewers or not event["evidence"].strip():
                raise ValueError("Independent review required")
            case["review"] = event["evidence"]
        if action == "accept":
            case["due"] = date.fromisoformat(event["expires"])
            if case["due"] <= stamp:
                raise ValueError("Acceptance must expire in the future")
        case["history"].append(event["id"])
        case.update(last=stamp, state=TRANSITIONS[case["state"]][action])
    rows = []
    for key, case in sorted(cases.items()):
        state = case["state"]
        late = case["due"] <= today
        status = "clear" if state == "closed" else "hold" if late else "review"
        next_step = {"verification": "Request independent retest.", "accepted": "Reassess the exception.",
                     "closed": "Monitor for recurrence."}.get(state, "Complete treatment and submit evidence.")
        rows.append(decision(status, key + " · " + case["service"], state.title(), next_step,
                             case["owner"], due=str(case["due"]), events=case["history"],
                             proof=case["proof"], review=case.get("review")))
    return rows
