import json
import tempfile
import unittest
from pathlib import Path

from brainmap import exporter, notes


class TestNoteExporter(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.tmp_dir.name) / "export.db"
        notes.create_note("Meeting", "Discuss CI pipeline", folder="Work", is_pinned=True, db_path=self.db_path)

    def tearDown(self):
        self.tmp_dir.cleanup()

    def test_export_json_and_markdown(self):
        json_path = Path(self.tmp_dir.name) / "backup.json"
        md_path = Path(self.tmp_dir.name) / "backup.md"

        exporter.export_notes_json(json_path, db_path=self.db_path)
        data = json.loads(json_path.read_text(encoding="utf-8"))
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["title"], "Meeting")

        exporter.export_notes_markdown(md_path, db_path=self.db_path)
        md_text = md_path.read_text(encoding="utf-8")
        self.assertIn("# BrainMap Notes Export", md_text)
        self.assertIn("## Meeting [Pinned]", md_text)


if __name__ == "__main__":
    unittest.main()
