import unittest
from test_contract import example
from engine import evaluate


class Decisions(unittest.TestCase):

    def test_self_approval_rejected(self):
        d = example()
        d["reviewers"].append("ops")
        d["events"][3]["actor"] = "ops"
        with self.assertRaises(ValueError):
            evaluate(d)

    def test_recurrence(self):
        d = example()
        d["events"].append(d["events"][0] | {"action":"reopen","date":"2026-05-28","id":"new"})
        self.assertEqual(evaluate(d)[0]["status"], "review")

    def test_replay_rejected(self):
        d = example()
        d["events"].append(d["events"][0])
        with self.assertRaises(ValueError):
            evaluate(d)

    def test_before_expiry(self):
        d = example()
        d["as_of"] = "2026-05-29"
        self.assertEqual(evaluate(d)[1]["status"], "review")

    def test_same_person_with_different_spelling(self):
        d = example()
        d["reviewers"].append(" OPS ")
        d["events"][3]["actor"] = " OPS "
        with self.assertRaises(ValueError):
            evaluate(d)

    def test_rejection_does_not_verify_new_proof(self):
        d = example()
        d["events"][3]["action"] = "reject"
        d["events"].append(d["events"][2] | {"id": "E9", "date": "2026-05-12",
                                             "evidence": "new report"})
        row = evaluate(d)[0]
        self.assertIsNone(row["metrics"]["review"])
        self.assertEqual(row["metrics"]["proof"], "new report")
        self.assertIn("E3", row["metrics"]["events"])

    def test_reviewer_list_must_be_explicit(self):
        d = example()
        d["reviewers"] = "ops-qa"
        with self.assertRaises(ValueError):
            evaluate(d)

    def test_padded_risk_id_rejected(self):
        d = example()
        d["events"][0]["risk"] = " R1 "
        with self.assertRaises(ValueError):
            evaluate(d)

    def test_due_date_before_opening(self):
        d = example()
        d["events"][0]["due"] = "2026-04-28"
        with self.assertRaises(ValueError):
            evaluate(d)
