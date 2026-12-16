import unittest
import csv
from datetime import date
from risk import band, rank


class Register(unittest.TestCase):
    def setUp(self):
        with open("register.csv") as stream:
            self.rows = list(csv.DictReader(stream))
        self.today = date(2026, 6, 30)

    def test_boundaries(self):
        self.assertEqual([band(i) for i in [4,5,9,10,15,16]],
                         ["Low","Moderate","Moderate","High","High","Critical"])

    def test_flags(self):
        results = rank(self.rows, self.today)
        self.assertEqual(results[0][-1], "ESCALATE,VERIFY")
        self.assertEqual(results[1][-1], "OVERDUE")

    def test_invalid(self):
        self.rows[0]["residual_i"] = "0"
        with self.assertRaises(ValueError):
            rank(self.rows, self.today)
