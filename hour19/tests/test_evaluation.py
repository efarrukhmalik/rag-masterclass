import unittest
from evaluate import coverage, score, evaluate

class Metrics(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(evaluate(), ["9/9", "8/9", "9/9"])
        self.assertEqual(coverage(["a","b"], ["a"]),
                         [1,0,0])
        self.assertEqual(coverage([], []), ["NA"]*3)

    def test_denominators(self):
        rows = [(1,1,1), (1,1,1), (1,0,0), (0,0,1)]
        self.assertEqual(score(rows), ("2/3", "3/4"))
        self.assertEqual(score([]), ("NA", "NA"))
        self.assertEqual(score([(0,0,0)]), ("NA", "0/1"))
