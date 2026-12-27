import unittest
from unittest.mock import patch
from argparse import Namespace
from main import run
from context import encode, cases
from fixtures_demo import examples

class Review(unittest.TestCase):
    def test_candidate(self):
        a = Namespace(question=cases[0][1], top_k=3,
                      action="ask", mode="keyword",
                      model="fixture", pin="x", review=False)
        raw = encode(examples["single"])
        with patch("main.attempt",
                   return_value=("UNVERIFIED", raw)):
            public = run(a)
            self.assertEqual(public["status"],
                             "REVIEW_REQUIRED")
            self.assertNotIn("private_candidate", public)
            a.review = True
            self.assertEqual(run(a)["private_candidate"],
                             examples["single"])
        for bad in ("{", encode(examples["unknown"]),
                    raw.replace("5:00", "9:15")):
            with patch("main.attempt",
                       return_value=("UNVERIFIED", bad)):
                self.assertEqual(run(a)["status"],
                                 "HOLD_FOR_REVIEW")
