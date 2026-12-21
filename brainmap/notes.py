"""Core note operations for the BrainMap mobile-style note application."""

from pathlib import Path

from brainmap.database import DEFAULT_DB_PATH, current_timestamp, initialize_database, open_db


def _normalize_title(title: str) -> str:
    """Trim whitespace from note titles and fall back to 'Untitled' if empty."""
    cleaned = (title or "").strip()
    return cleaned if cleaned else "Untitled"


def create_note(
    title: str = "Untitled",
    content: str = "",
    folder: str = "Notes",
    is_pinned: bool = False,
    db_path: Path | str = DEFAULT_DB_PATH,
) -> int:
    """Insert a new note and return its ID."""
    initialize_database(db_path)
    now = current_timestamp()
    normalized_title = _normalize_title(title)
    with open_db(db_path) as conn:
        cursor = conn.execute(
            """
            INSERT INTO notes (title, content, folder, is_pinned, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (normalized_title, content, folder, int(is_pinned), now, now),
        )
        return int(cursor.lastrowid)


def get_note(note_id: int, db_path: Path | str = DEFAULT_DB_PATH) -> dict | None:
    """Fetch a single note by ID."""
    initialize_database(db_path)
    with open_db(db_path) as conn:
        row = conn.execute("SELECT * FROM notes WHERE id = ?", (note_id,)).fetchone()
        return dict(row) if row else None


def list_notes(
    folder: str | None = None,
    db_path: Path | str = DEFAULT_DB_PATH,
) -> list[dict]:
    """List notes ordered with pinned items first, then most recently updated."""
    initialize_database(db_path)
    with open_db(db_path) as conn:
        if folder:
            rows = conn.execute(
                """
                SELECT * FROM notes
                WHERE folder = ?
                ORDER BY is_pinned DESC, updated_at DESC, id DESC
                """,
                (folder,),
            ).fetchall()
        else:
            rows = conn.execute(
                """
                SELECT * FROM notes
                ORDER BY is_pinned DESC, updated_at DESC, id DESC
                """
            ).fetchall()
        return [dict(r) for r in rows]


def update_note(
    note_id: int,
    title: str,
    content: str,
    folder: str | None = None,
    db_path: Path | str = DEFAULT_DB_PATH,
) -> bool:
    """Update an existing note's title, content, and optional folder."""
    initialize_database(db_path)
    now = current_timestamp()
    normalized_title = _normalize_title(title)
    with open_db(db_path) as conn:
        if folder is not None:
            cur = conn.execute(
                """
                UPDATE notes
                SET title = ?, content = ?, folder = ?, updated_at = ?
                WHERE id = ?
                """,
                (normalized_title, content, folder, now, note_id),
            )
        else:
            cur = conn.execute(
                """
                UPDATE notes
                SET title = ?, content = ?, updated_at = ?
                WHERE id = ?
                """,
                (normalized_title, content, now, note_id),
            )
        return cur.rowcount > 0


def toggle_pin(note_id: int, db_path: Path | str = DEFAULT_DB_PATH) -> bool | None:
    """Toggle a note's pinned state and return the new boolean state, or None if missing."""
    initialize_database(db_path)
    now = current_timestamp()
    with open_db(db_path) as conn:
        row = conn.execute("SELECT is_pinned FROM notes WHERE id = ?", (note_id,)).fetchone()
        if not row:
            return None
        new_state = 0 if row["is_pinned"] else 1
        conn.execute(
            "UPDATE notes SET is_pinned = ?, updated_at = ? WHERE id = ?",
            (new_state, now, note_id),
        )
        return bool(new_state)


def delete_note(note_id: int, db_path: Path | str = DEFAULT_DB_PATH) -> bool:
    """Delete a note by ID."""
    initialize_database(db_path)
    with open_db(db_path) as conn:
        cur = conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        return cur.rowcount > 0


def search_notes(query: str, db_path: Path | str = DEFAULT_DB_PATH) -> list[dict]:
    """Search notes by case-insensitive substring match in title or content."""
    initialize_database(db_path)
    pattern = f"%{query.strip()}%"
    with open_db(db_path) as conn:
        rows = conn.execute(
            """
            SELECT * FROM notes
            WHERE title LIKE ? OR content LIKE ?
            ORDER BY is_pinned DESC, updated_at DESC, id DESC
            """,
            (pattern, pattern),
        ).fetchall()
        return [dict(r) for r in rows]
