import unittest
import subprocess
import sys
from questions import cases
from load_sources import root

def call(*args):
    return subprocess.run(
        [sys.executable, "-B", "main.py", *args],
        cwd=root, capture_output=True, text=True)

class Command(unittest.TestCase):
    def test_modes(self):
        for mode in ("keyword", "sparse", "hybrid"):
            r = call("ask", cases[9][1], "--mode", mode)
            self.assertEqual(r.returncode, 0)
            for text in ("EVIDENCE_ONLY", "[MD-02@2]",
                         "5:00 p.m.", "[MD-04@1]", "12 people"):
                self.assertIn(text, r.stdout)
            self.assertNotIn("MD-02@1", r.stdout)

    def test_stops(self):
        r = call("ask", cases[8][1])
        self.assertIn("NOT_FOUND", r.stdout)
        self.assertNotEqual(call("ask", " ").returncode, 0)
        for pair in [("--top-k", "0"), ("--mode", "other"),
                     ("--model", "unpaired")]:
            r = call("ask", "desk", *pair)
            self.assertEqual(r.returncode, 2)
