import tempfile
import unittest
from pathlib import Path

from brainmap import notes


class TestNotesCore(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.tmp_dir.name) / "test_notes.db"

    def tearDown(self):
        self.tmp_dir.cleanup()

    def test_create_and_get_note(self):
        note_id = notes.create_note(
            title="Grocery List",
            content="Milk, Apples, Coffee",
            folder="Personal",
            db_path=self.db_path,
        )
        fetched = notes.get_note(note_id, db_path=self.db_path)
        self.assertIsNotNone(fetched)
        self.assertEqual(fetched["title"], "Grocery List")
        self.assertEqual(fetched["folder"], "Personal")

    def test_whitespace_title_defaults_to_untitled(self):
        note_id = notes.create_note(title="   ", content="Quick memo", db_path=self.db_path)
        fetched = notes.get_note(note_id, db_path=self.db_path)
        self.assertEqual(fetched["title"], "Untitled")

    def test_toggle_pin_orders_pinned_first(self):
        first_id = notes.create_note("Older Note", "First", db_path=self.db_path)
        notes.create_note("Newer Note", "Second", db_path=self.db_path)
        pinned_state = notes.toggle_pin(first_id, db_path=self.db_path)
        self.assertTrue(pinned_state)
        ordered = notes.list_notes(db_path=self.db_path)
        self.assertEqual(ordered[0]["id"], first_id)

    def test_update_and_delete_note(self):
        note_id = notes.create_note("Draft", "Initial text", db_path=self.db_path)
        updated = notes.update_note(note_id, "Final", "Updated text", db_path=self.db_path)
        self.assertTrue(updated)
        self.assertEqual(notes.get_note(note_id, db_path=self.db_path)["title"], "Final")
        self.assertTrue(notes.delete_note(note_id, db_path=self.db_path))
        self.assertIsNone(notes.get_note(note_id, db_path=self.db_path))

    def test_search_notes(self):
        notes.create_note("Exam Prep", "Review GitHub Actions CI", db_path=self.db_path)
        notes.create_note("Ideas", "Build mobile sync", db_path=self.db_path)
        matches = notes.search_notes("GitHub", db_path=self.db_path)
        self.assertEqual(len(matches), 1)
        self.assertEqual(matches[0]["title"], "Exam Prep")


if __name__ == "__main__":
    unittest.main()
