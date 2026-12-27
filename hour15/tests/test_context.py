import unittest
from context import pack, reopen, cases, encode

class Budget(unittest.TestCase):
    def test_exact(self):
        q = cases[9][1]
        two = reopen(pack(q, k=2))
        n = len(encode(two["evidence"]))
        self.assertEqual(reopen(pack(q, n, 2)), two
                         | {"limit": n})
        cut = reopen(pack(q, n-1, 2))
        self.assertEqual(cut["status"], "HOLD_FOR_REVIEW")
        self.assertEqual(cut["omitted"], ["MD-04@1"])
        self.assertEqual(reopen(pack(q, 2))["evidence"], [])
        self.assertEqual(reopen(pack(cases[8][1]))["status"],
                         "NOT_FOUND")
