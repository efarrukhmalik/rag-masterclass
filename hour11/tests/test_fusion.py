import unittest
from hybrid import fuse, hybrid, checked, cases

def toy(order):
    return [dict(chunk_id=f"MD-{i:02}@1#01", score=None)
            for i in order]

class Fusion(unittest.TestCase):
    def test_swap(self):
        a = toy([2, 1, 8])
        b = toy([2, 8, 1])
        hits = fuse(a, b)
        self.assertAlmostEqual(hits[0]["score"], 2/61)
        self.assertEqual(hits[1]["chunk_id"], "MD-01@1#01")
        for h in hits[1:]:
            self.assertAlmostEqual(h["score"], 1/62+1/63)
        self.assertAlmostEqual(fuse(a, a)[1]["score"],
                               2/62)
        self.assertAlmostEqual(fuse(a, [])[0]["score"],
                               1/61)
        self.assertEqual(fuse([], []), [])

    def test_real(self):
        rows, idx = checked()
        self.assertEqual(hybrid(cases[8][1], rows, idx),
                         ("NOT_FOUND", []))
        hits = hybrid(cases[9][1], rows, idx)[1]
        self.assertEqual([h["source_id"] for h in hits],
                         ["MD-02@1", "MD-04@1", "MD-01@1"])
