"""SQLite database layer for BrainMap notes."""

from contextlib import contextmanager
from datetime import datetime
from pathlib import Path
import sqlite3

DEFAULT_DB_PATH = Path(__file__).resolve().parent.parent / "data" / "notes.db"


@contextmanager
def open_db(db_path: Path | str = DEFAULT_DB_PATH):
    """Context manager that opens, commits/rolls back, and closes a SQLite connection."""
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def initialize_database(db_path: Path | str = DEFAULT_DB_PATH) -> None:
    """Create the notes table if it does not already exist."""
    path = Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open_db(path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                content TEXT NOT NULL DEFAULT '',
                folder TEXT NOT NULL DEFAULT 'Notes',
                is_pinned INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )


def current_timestamp() -> str:
    """Return an ISO-8601 timestamp with second precision."""
    return datetime.now().isoformat(timespec="seconds")
