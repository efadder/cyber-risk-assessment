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
