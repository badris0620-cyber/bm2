import tempfile
import unittest
from pathlib import Path

from brainmap import notes


class TestNoteArchiveAndWordCount(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.tmp_dir.name) / "archive.db"

    def tearDown(self):
        self.tmp_dir.cleanup()

    def test_archive_and_unarchive_note(self):
        nid = notes.create_note("Old Notes", "Lecture summary from last week", db_path=self.db_path)
        self.assertTrue(notes.archive_note(nid, db_path=self.db_path))
        self.assertEqual(len(notes.list_notes(db_path=self.db_path)), 0)
        self.assertEqual(len(notes.list_notes(include_archived=True, db_path=self.db_path)), 1)

        self.assertTrue(notes.unarchive_note(nid, db_path=self.db_path))
        self.assertEqual(len(notes.list_notes(db_path=self.db_path)), 1)

    def test_note_word_count(self):
        nid = notes.create_note("Study Guide", "Git branches pull requests CI", db_path=self.db_path)
        self.assertEqual(notes.note_word_count(nid, db_path=self.db_path), 7)

    def test_archive_unpins_pinned_note(self):
        nid = notes.create_note("Pinned Task", "Important memo", is_pinned=True, db_path=self.db_path)
        self.assertTrue(notes.archive_note(nid, db_path=self.db_path))
        archived = notes.get_note(nid, db_path=self.db_path)
        self.assertEqual(archived["is_archived"], 1)
        self.assertEqual(archived["is_pinned"], 0)


if __name__ == "__main__":
    unittest.main()
