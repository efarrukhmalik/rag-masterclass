import unittest
from evidence import packet
from questions import cases
from rewrite import compare

expected = [
    "02:3 01:2 08:2", "03:3", "04:3 06:2",
    "05:5 01:2 03:2", "06:3 04:2", "07:3",
    "08:4 02:1", "01:3 02:2 05:2", "",
    "02:3 04:3 01:2", "02:4 08:4 01:1",
    "01:1 02:1 05:1"
]

class Baseline(unittest.TestCase):
    def test_order(self):
        self.assertEqual(len(cases), 12)
        for n, (label, q) in enumerate(cases):
            with self.subTest(case=label):
                self.assertEqual(label, f"Q{n+1:02}")
                want = []
                for pair in expected[n].split():
                    key, score = pair.split(":")
                    rev = "@2" if key == "02" else "@1"
                    want.append(("MD-" + key + rev,
                                 int(score)))
                result = packet(q)
                got = [(h["source_id"], h["score"])
                       for h in result["hits"]]
                self.assertEqual(got, want)
                state = ("EVIDENCE_ONLY" if want
                         else "NOT_FOUND")
                self.assertEqual(result["status"], state)
                self.assertEqual(compare(q)["after"],
                                 result)

    def test_alias(self):
        pair = compare("field glasses")
        self.assertEqual(pair["before"]["hits"], [])
        hits = pair["after"]["hits"]
        self.assertEqual(len(hits), 1)
        self.assertEqual(hits[0]["source_id"], "MD-03@1")
        self.assertEqual(hits[0]["score"], 1)
