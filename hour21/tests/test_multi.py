import unittest
from multi_question import combine, cases
from context import pack, reopen
from retrieve import search, chunk_records, load

class Parts(unittest.TestCase):
    def test_join(self):
        q = cases[9][1]
        parts = [cases[0][1], cases[2][1]]
        x = combine(q, parts)
        self.assertEqual(x["evidence"],
                         reopen(pack(q, k=2))["evidence"])
        self.assertEqual(combine(q, parts, 234)["status"],
                         "HOLD_FOR_REVIEW")
        twice = combine(q, [parts[0]]*2)
        self.assertEqual(len(twice["evidence"]), 1)
        self.assertEqual(len(twice["links"]), 2)

    def test_missing(self):
        rows = [r for r in chunk_records(load())
                if r["doc_id"] != "MD-04"]
        hits = search(cases[2][1], rows)[1]
        self.assertEqual(hits[0]["source_id"], "MD-06@1")
        self.assertFalse(any("12 people" in h["text"]
                             for h in hits))
