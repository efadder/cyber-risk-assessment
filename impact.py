"""Measures defined for this lab. Inputs are two independent offline evaluations."""


def measures(data, rows):
    return {
        "Open or accepted cases due for escalation": sum(r["status"] == "hold" for r in rows),
        "Cases awaiting independent review": sum(r["evidence"] == "Verification" for r in rows),
        "Cases with verified closure": sum(r["status"] == "clear" for r in rows),
    }


GUIDANCE = (
    "Keep expired exceptions visible. A new deadline is a commitment to follow up. Only an "
    "independent verification closes the case."
)


def validate_pair(before, after):
    events = before["events"]
    if after["events"][:len(events)] != events or after["as_of"] < before["as_of"]:
        raise ValueError("Retest must preserve prior events and move forward in time")
