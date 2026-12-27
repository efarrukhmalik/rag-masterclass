import unittest
from security_filter import public, fixtures, current
from vector_index import build, checked
from context import pack, encode, chunk_records, cases
from generator import messages
from citation_validator import validate
from fixtures_demo import candidate, sample
from evidence import packet

class Access(unittest.TestCase):
    def test_exclusion(self):
        mixed = chunk_records(current() + fixtures)
        rows = public(mixed)
        self.assertEqual(len(rows), 8)
        self.assertEqual(build(rows), checked()[1])
        q = cases[0][1]
        s = pack(q)
        self.assertIn("MD-02@2", s)
        surfaces = encode([packet(q), s, messages(s),
                           build(rows)])
        for word in ["MD-X1", "MD-R1", "PINE-DEMO-7",
                     "6:00 p.m.", "inventory", "quarantined"]:
            self.assertNotIn(word, surfaces)
        for d in fixtures:
            ref = d["doc_id"] + "@1"
            bad = sample(ref, d["text"], "A claim")
            with self.assertRaises(ValueError):
                validate(encode(candidate(bad)), s)

    def test_absence(self):
        q = "staff inventory label"
        self.assertEqual(packet(q)["hits"], [])
        self.assertEqual(packet(q)["status"], "NOT_FOUND")
        with self.assertRaises(ValueError):
            messages(pack(q))
        rows = chunk_records(current())
        rows[0].update(text=fixtures[0]["text"])
        with self.assertRaises(ValueError):
            public(rows)
