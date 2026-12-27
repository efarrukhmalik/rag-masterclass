import unittest
from generator import attempt, pack, encode
from fixtures_demo import examples
from questions import cases

class Transport(unittest.TestCase):
    def test_fake(self):
        name, pin = "demo:offline", "a"*64
        raw = encode(examples["single"])
        def fake(route, body=None):
            if route == "/api/tags":
                return {"models": [dict(name=name,
                                        digest=pin)]}
            self.assertEqual(route, "/api/chat")
            self.assertIs(body["stream"], False)
            self.assertEqual(body["model"], name)
            msg = dict(role="assistant", content=raw)
            return dict(model=name, done=True, message=msg)
        s = pack(cases[0][1])
        self.assertEqual(attempt(s, name, pin, fake),
                         ("UNVERIFIED", raw))
        def timeout(*args):
            raise TimeoutError()
        self.assertEqual(attempt(s, name, pin, timeout),
                         ("MODEL_UNAVAILABLE", None))
        self.assertEqual(attempt(s, send=timeout),
                         ("EVIDENCE_ONLY", None))
