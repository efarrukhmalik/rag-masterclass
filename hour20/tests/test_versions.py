import unittest
from versioning import edition, select
from vector_index import checked, build
from context import pack, reopen, cases
from citation_validator import validate
from fixtures_demo import examples
from context import encode

class Revision(unittest.TestCase):
    def test_conflict(self):
        docs, policy = edition()
        policy["MD-02@1"].update(active=True,
                                 status="approved")
        with self.assertRaises(ValueError):
            select(docs, policy)

    def test_current(self):
        rows, idx = checked()
        self.assertEqual(len(rows), 8)
        self.assertEqual(len(edition()[0]), 9)
        self.assertNotIn("MD-02@1", encode(idx))
        for i in [0, 9]:
            s = pack(cases[i][1])
            self.assertIn("5:00 p.m.", s)
            self.assertNotIn("MD-02@1", s)
            stale = encode(examples["single"]).replace(
                "MD-02@2", "MD-02@1")
            with self.assertRaises(ValueError):
                validate(stale, s)
        self.assertIn("12 people", pack(cases[2][1]))
