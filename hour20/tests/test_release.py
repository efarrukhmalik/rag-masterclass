import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from unittest.mock import patch
import json
import vector_index as v
from load_sources import load, data

class Release(unittest.TestCase):
    def test_stale(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / "index.json"
            _, idx = v.checked()
            idx["stamp"] = "old"
            p.write_text(json.dumps(idx), encoding="utf-8")
            with patch.object(v, "path", p):
                with self.assertRaises(ValueError):
                    v.checked()

    def test_bad_source(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp).resolve()
            original = data / "manifest.json"
            (folder / "manifest.json").write_bytes(
                original.read_bytes())
            p = folder / "handbook.json"
            with patch("load_sources.data", folder):
                with self.assertRaises(ValueError):
                    load()
                for raw in ("", "{", "[]", "x"*32769):
                    p.write_text(raw, encoding="utf-8")
                    with self.assertRaises(ValueError):
                        load()

    def test_model_metadata(self):
        from measure import compatible
        a = dict(status="MODEL", model="example:one",
                 version="a"*64, dimensions=3, corpus="b"*64)
        self.assertTrue(compatible(a, a.copy()))
        for field in a:
            other = dict(a)
            other[field] = None
            self.assertFalse(compatible(a, other))
