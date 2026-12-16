"""Validate a treatment register and rank by current residual risk."""
import argparse
import csv
from datetime import date


def band(score):
    return "Critical" if score >= 16 else "High" if score >= 10 else "Moderate" if score >= 5 else "Low"


def rank(rows, today):
    result, seen = [], set()
    for row in rows:
        if not all(row[k].strip() for k in ("id", "owner", "scenario", "evidence", "treatment")):
            raise ValueError("Missing context")
        if row["id"] in seen or row["confidence"] not in ("high", "medium", "low"):
            raise ValueError("Duplicate ID or invalid confidence")
        seen.add(row["id"])
        a, b, c, d = [int(row[k]) for k in ("initial_l", "initial_i", "residual_l", "residual_i")]
        if not all(1 <= n <= 5 for n in (a, b, c, d)):
            raise ValueError("Rating outside 1..5")
        due = date.fromisoformat(row["next_review"])
        flags = []
        if c*d >= 16:
            flags.append("ESCALATE")
        if due < today:
            flags.append("OVERDUE")
        if row["confidence"] == "low":
            flags.append("VERIFY")
        result.append((row["id"], a*b, c*d, band(c*d), row["owner"], due, ",".join(flags)))
    return sorted(result, key=lambda r: (-r[2], r[5], r[0]))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("register", type=argparse.FileType())
    p.add_argument("--as-of", type=date.fromisoformat, default=date.today())
    args = p.parse_args()
    print("ID | Initial | Residual | Band | Owner | Review | Flags")
    for entry in rank(csv.DictReader(args.register), args.as_of):
        print(*entry, sep=" | ")
