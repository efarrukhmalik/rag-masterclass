import unittest
from context import pack, encode, cases
from fixtures_demo import examples
from citation_validator import validate

class Citations(unittest.TestCase):
    def test_shape(self):
        for key, i in [("single", 0), ("double", 9),
                       ("wrong", 2)]:
            obj = examples[key]
            self.assertEqual(validate(encode(obj),
                                      pack(cases[i][1])), obj)

    def test_reject(self):
        s = pack(cases[0][1], k=1)
        raw = encode(examples["single"])
        for fault in ["{", "x"*6001, "[]",
                      raw.replace("5:00", "8:15"),
                      encode(examples["unknown"]),
                      encode(examples["double"]),
                      encode(dict(status="CANDIDATE",
                                  claims=[], message=""))]:
            with self.assertRaises(ValueError):
                validate(fault, s)
