import unittest
import json
from evidence import packet, verify
from questions import cases

class Evidence(unittest.TestCase):
    def test_round_trip(self):
        item = packet(cases[4][1])
        copy = json.loads(json.dumps(item))
        verify(copy)
        hit = copy["hits"][0]
        self.assertEqual(hit["source_id"], "MD-06@1")
        self.assertIn("24 hours", hit["text"])
        del hit["chunk_id"]
        with self.assertRaises(ValueError):
            verify(copy)

    def test_empty(self):
        item = packet(cases[8][1])
        self.assertEqual(item["status"], "NOT_FOUND")
        self.assertEqual(item["hits"], [])
