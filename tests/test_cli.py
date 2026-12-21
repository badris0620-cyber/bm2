import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from brainmap.cli import run_cli


class TestBrainMapCLI(unittest.TestCase):
    def setUp(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.tmp_dir.name) / "cli_notes.db"

    def tearDown(self):
        self.tmp_dir.cleanup()

    def _run(self, *args: str) -> tuple[int, str]:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = run_cli(["--db", str(self.db_path), *args])
        return code, buf.getvalue()

    def test_add_list_pin_and_stats(self):
        code, out = self._run("add", "Morning Tasks", "Buy coffee and notebook", "--pin")
        self.assertEqual(code, 0)
        self.assertIn("Created note #1", out)

        code, out = self._run("list")
        self.assertEqual(code, 0)
        self.assertIn("[PIN]", out)
        self.assertIn("Morning Tasks", out)

        code, out = self._run("stats")
        self.assertEqual(code, 0)
        self.assertIn("Total notes: 1 (Pinned: 1)", out)

    def test_demo_command_populates_sample_notes(self):
        code, out = self._run("demo")
        self.assertEqual(code, 0)
        self.assertIn("Quick Reminder", out)
        self.assertIn("Shopping List", out)


if __name__ == "__main__":
    unittest.main()
