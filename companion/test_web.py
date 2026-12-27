from http.client import HTTPConnection
from pathlib import Path
from threading import Thread
from urllib.parse import urlencode
import unittest

from web import create_server


class CompanionTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = create_server()
        cls.thread = Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def read(self, endpoint, expected_status=200):
        connection = HTTPConnection("127.0.0.1", self.server.server_port, timeout=5)
        try:
            connection.request("GET", endpoint)
            with connection.getresponse() as response:
                self.assertEqual(response.status, expected_status)
                return response.read().decode("utf-8")
        finally:
            connection.close()

    def search(self, question, mode="hybrid"):
        return self.read("/?" + urlencode({"q": question, "mode": mode, "limit": 2}))

    def test_landing_page_and_chapters(self):
        self.assertIn("Find evidence", self.read("/"))
        index = self.read("/chapters")
        root = Path(__file__).resolve().parents[1]
        for hour in range(1, 22):
            self.assertIn(f'href="/chapter/{hour:02}"', index)
            title = (root / f"hour{hour:02}" / "README.md").read_text(encoding="utf-8").splitlines()[0]
            self.assertIn(title.removeprefix("# "), self.read(f"/chapter/{hour:02}"))
        self.assertIn("evidence log", self.read("/hour01-evidence"))
        self.assertIn("Final handbook assistant", self.read("/chapter/final"))

    def test_search_uses_active_passages_in_all_three_modes(self):
        question = "When does the equipment desk close on Saturdays and how many people can the group room hold?"
        for mode in ("keyword", "sparse", "hybrid"):
            with self.subTest(mode=mode):
                page = self.search(question, mode)
                self.assertIn("EVIDENCE_ONLY", page)
                self.assertIn("MD-02@2", page)
                self.assertIn("5:00 p.m.", page)
                self.assertIn("12 people", page)
                self.assertNotIn("MD-02@1", page)

    def test_no_answer_and_safe_rendering(self):
        self.assertIn("NOT_FOUND", self.search("What is the parking fee?"))
        self.assertIn("INVALID_QUERY", self.search(""))
        self.assertIn("&lt;script&gt;", self.search("<script>"))
        self.read("/final/data/handbook.json", expected_status=404)


if __name__ == "__main__":
    unittest.main()
