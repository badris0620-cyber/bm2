import unittest
from pathlib import Path


class TestProjectSetup(unittest.TestCase):
    def test_pre_commit_hook_exists(self):
        hook = Path(__file__).resolve().parent.parent / ".githooks" / "pre-commit"
        self.assertTrue(hook.exists(), "Pre-commit hook script must exist")


if __name__ == "__main__":
    unittest.main()
