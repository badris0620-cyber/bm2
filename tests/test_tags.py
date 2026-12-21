import tempfile
import unittest
from pathlib import Path

from brainmap import notes


class TestNoteTags(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.tmp_dir.name) / "tags.db"

    def tearDown(self):
        self.tmp_dir.cleanup()

    def test_add_remove_and_filter_tags(self):
        nid = notes.create_note("Project Roadmap", "Milestone tasks", db_path=self.db_path)
        tags = notes.add_tag(nid, "work", db_path=self.db_path)
        self.assertEqual(tags, ["work"])

        tags = notes.add_tag(nid, "urgent", db_path=self.db_path)
        self.assertEqual(tags, ["work", "urgent"])

        filtered = notes.filter_by_tag("urgent", db_path=self.db_path)
        self.assertEqual(len(filtered), 1)
        self.assertEqual(filtered[0]["id"], nid)

        remaining = notes.remove_tag(nid, "urgent", db_path=self.db_path)
        self.assertEqual(remaining, ["work"])

    def test_tag_deduplication_and_normalization(self):
        nid = notes.create_note("Release Notes", "Check tags", db_path=self.db_path)
        notes.add_tag(nid, "Work", db_path=self.db_path)
        tags = notes.add_tag(nid, " work ", db_path=self.db_path)
        self.assertEqual(tags, ["work"])
        tags = notes.add_tag(nid, "   ", db_path=self.db_path)
        self.assertEqual(tags, ["work"])


if __name__ == "__main__":
    unittest.main()
