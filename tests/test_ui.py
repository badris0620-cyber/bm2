import json
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from pathlib import Path

from brainmap.ui import create_server


class TestBrainMapUI(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.tmp_dir.name) / "ui_notes.db"
        self.server = create_server(host="127.0.0.1", port=0, db_path=self.db_path)
        self.port = self.server.server_address[1]
        self.base_url = f"http://127.0.0.1:{self.port}"
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2)
        self.tmp_dir.cleanup()

    def _req(self, path: str, method: str = "GET", payload: dict | None = None) -> tuple[int, str]:
        data = json.dumps(payload).encode("utf-8") if payload is not None else None
        headers = {"Content-Type": "application/json"} if data is not None else {}
        req = urllib.request.Request(f"{self.base_url}{path}", data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req) as resp:
                return resp.status, resp.read().decode("utf-8")
        except urllib.error.HTTPError as err:
            return err.code, err.read().decode("utf-8")

    def test_html_page_serves_planner_ui(self):
        status, html = self._req("/")
        self.assertEqual(status, 200)
        self.assertIn("BrainMap Notes", html)
        self.assertIn("analogClock", html)
        self.assertIn("calGrid", html)

    def test_full_note_lifecycle_via_ui_api(self):
        # 1. Create note
        status, body = self._req(
            "/api/notes",
            method="POST",
            payload={"title": "Sprint Plan", "content": "Review PR and merge", "folder": "Work"},
        )
        self.assertEqual(status, 201)
        note_id = json.loads(body)["note"]["id"]

        # 2. Update note & verify word count
        status, body = self._req(
            f"/api/notes/{note_id}",
            method="PUT",
            payload={"title": "   ", "content": "One two three four", "folder": "Work"},
        )
        self.assertEqual(status, 200)
        updated = json.loads(body)["note"]
        self.assertEqual(updated["title"], "Untitled")
        self.assertEqual(updated["word_count"], 5)

        # 3. Pin note and filter pinned
        status, body = self._req(f"/api/notes/{note_id}/pin", method="POST")
        self.assertEqual(status, 200)
        self.assertTrue(json.loads(body)["is_pinned"])

        status, body = self._req("/api/notes?view=pinned")
        self.assertEqual(len(json.loads(body)["notes"]), 1)

        # 4. Tags add/filter/remove
        self._req(f"/api/notes/{note_id}/tags", method="POST", payload={"tag": "Urgent"})
        status, body = self._req(f"/api/notes/{note_id}/tags", method="POST", payload={"tag": " urgent "})
        self.assertEqual(json.loads(body)["tags"], ["urgent"])

        status, body = self._req("/api/notes?tag=urgent")
        self.assertEqual(len(json.loads(body)["notes"]), 1)

        status, body = self._req(f"/api/notes/{note_id}/tags/urgent", method="DELETE")
        self.assertEqual(json.loads(body)["tags"], [])

        # 5. Search & folder filter
        status, body = self._req("/api/notes?q=three&folder=Work")
        self.assertEqual(len(json.loads(body)["notes"]), 1)

        # 6. Export JSON and Markdown
        status, json_export = self._req("/api/export?format=json")
        self.assertEqual(status, 200)
        self.assertEqual(len(json.loads(json_export)), 1)

        status, md_export = self._req("/api/export?format=md")
        self.assertEqual(status, 200)
        self.assertIn("# BrainMap Notes Export", md_export)

        # 7. Archive clears pin & unarchive restores
        status, _ = self._req(f"/api/notes/{note_id}/archive", method="POST")
        self.assertEqual(status, 200)
        status, body = self._req("/api/notes?view=archived")
        archived_notes = json.loads(body)["notes"]
        self.assertEqual(len(archived_notes), 1)
        self.assertEqual(archived_notes[0]["is_pinned"], 0)

        status, _ = self._req(f"/api/notes/{note_id}/unarchive", method="POST")
        self.assertEqual(status, 200)
        status, body = self._req("/api/notes?view=all")
        self.assertEqual(len(json.loads(body)["notes"]), 1)

        # 8. Delete note
        status, _ = self._req(f"/api/notes/{note_id}", method="DELETE")
        self.assertEqual(status, 200)
        status, body = self._req("/api/notes?view=all")
        self.assertEqual(len(json.loads(body)["notes"]), 0)

    def test_demo_and_invalid_id(self):
        status, _ = self._req("/api/demo", method="POST")
        self.assertEqual(status, 200)
        status, body = self._req("/api/notes?view=all")
        self.assertEqual(len(json.loads(body)["notes"]), 2)

        status, _ = self._req("/api/notes/not-an-id/pin", method="POST")
        self.assertEqual(status, 400)


if __name__ == "__main__":
    unittest.main()
