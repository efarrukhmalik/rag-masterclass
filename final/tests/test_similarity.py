import unittest
from similarity import cosine, dot, norm

class Geometry(unittest.TestCase):
    def test_angles(self):
        q = (1, 1, 0)
        self.assertEqual(dot(q, q), 2)
        self.assertAlmostEqual(norm(q), 2**0.5)
        for v, want in [
            (q, 1), ((1, 0, 1), 0.5),
            ((0, 0, 1), 0), ((2, 2, 0), 1),
            ((0, 0, 0), 0)
        ]:
            self.assertAlmostEqual(cosine(q, v), want)

    def test_bad_input(self):
        for bad in [[], [0], [1, True],
                    [1, float("nan")], [1, "2"]]:
            with self.assertRaises(ValueError):
                cosine([1, 0], bad)
