import unittest
from embed_adapter import embed

name, pin = "practice:fixture", "a"*64

class Adapter(unittest.TestCase):
    def run_case(self, vs):
        def fake(route, body=None):
            if route == "/api/tags":
                return {"models": [dict(name=name,
                                        digest=pin)]}
            self.assertEqual(route, "/api/embed")
            self.assertIs(body["truncate"], False)
            self.assertEqual(body["input"], ["a", "b"])
            self.assertEqual(body["model"], name)
            return dict(model=name, embeddings=vs)
        return embed(name, pin, ["a", "b"], fake)

    def test_shape(self):
        good = [[1, 0], [0, 1]]
        self.assertEqual(self.run_case(good), good)
        for bad in [[[1]], [[1], [1, 0]], [[1], [0]],
                    [[1], [float("inf")]]]:
            with self.assertRaises(ValueError):
                self.run_case(bad)
