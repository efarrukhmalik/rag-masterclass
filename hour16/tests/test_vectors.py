import unittest
from vector_index import build, sparse
from retrieve import load, chunk_records
from questions import cases

class Vectors(unittest.TestCase):
    def test_projection(self):
        rows = chunk_records(load())
        idx = build(rows)
        q = cases[0][1]
        result = sparse(q, rows, idx)
        first = result[1][0]
        self.assertEqual(first["source_id"], "MD-02@2")
        self.assertAlmostEqual(first["score"],
                               3 / (3*11)**0.5)
        self.assertEqual(result, sparse(
            q + " zzunknown", rows[::-1], idx))
        self.assertEqual(sparse(cases[8][1], rows, idx),
                         ("NOT_FOUND", []))
