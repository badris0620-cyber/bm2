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
    tags: str = "",
    db_path: Path | str = DEFAULT_DB_PATH,
) -> int:
    """Insert a new note and return its ID."""
    initialize_database(db_path)
    now = current_timestamp()
    normalized_title = _normalize_title(title)
    with open_db(db_path) as conn:
        cursor = conn.execute(
            """
            INSERT INTO notes (title, content, folder, tags, is_pinned, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (normalized_title, content, folder, tags, int(is_pinned), now, now),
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
    include_archived: bool = False,
    db_path: Path | str = DEFAULT_DB_PATH,
) -> list[dict]:
    """List notes ordered with pinned items first, then most recently updated."""
    initialize_database(db_path)
    clauses = []
    params: list = []
    if folder:
        clauses.append("folder = ?")
        params.append(folder)
    if not include_archived:
        clauses.append("is_archived = 0")
    where_sql = f"WHERE {' AND '.join(clauses)}" if clauses else ""
    with open_db(db_path) as conn:
        rows = conn.execute(
            f"""
            SELECT * FROM notes
            {where_sql}
            ORDER BY is_pinned DESC, updated_at DESC, id DESC
            """,
            params,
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


def add_tag(note_id: int, tag: str, db_path: Path | str = DEFAULT_DB_PATH) -> list[str] | None:
    """Attach a normalized, deduplicated tag to a note and return the updated list."""
    initialize_database(db_path)
    now = current_timestamp()
    normalized = tag.strip().lower()
    with open_db(db_path) as conn:
        row = conn.execute("SELECT tags FROM notes WHERE id = ?", (note_id,)).fetchone()
        if not row:
            return None
        existing = []
        for item in row["tags"].split(","):
            clean = item.strip().lower()
            if clean and clean not in existing:
                existing.append(clean)
        if normalized and normalized not in existing:
            existing.append(normalized)
        conn.execute(
            "UPDATE notes SET tags = ?, updated_at = ? WHERE id = ?",
            (",".join(existing), now, note_id),
        )
        return existing


def remove_tag(note_id: int, tag: str, db_path: Path | str = DEFAULT_DB_PATH) -> list[str] | None:
    """Remove a tag from a note and return the remaining tags."""
    initialize_database(db_path)
    now = current_timestamp()
    target = tag.strip().lower()
    with open_db(db_path) as conn:
        row = conn.execute("SELECT tags FROM notes WHERE id = ?", (note_id,)).fetchone()
        if not row:
            return None
        remaining = [t for t in row["tags"].split(",") if t and t.strip().lower() != target]
        conn.execute(
            "UPDATE notes SET tags = ?, updated_at = ? WHERE id = ?",
            (",".join(remaining), now, note_id),
        )
        return remaining


def filter_by_tag(tag: str, db_path: Path | str = DEFAULT_DB_PATH) -> list[dict]:
    """Return all notes carrying the given tag."""
    initialize_database(db_path)
    target = tag.strip().lower()
    result = []
    for note in list_notes(db_path=db_path):
        note_tags = [t.strip().lower() for t in note.get("tags", "").split(",") if t.strip()]
        if target in note_tags:
            result.append(note)
    return result


def delete_note(note_id: int, db_path: Path | str = DEFAULT_DB_PATH) -> bool:
    """Delete a note by ID."""
    initialize_database(db_path)
    with open_db(db_path) as conn:
        cur = conn.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        return cur.rowcount > 0


def archive_note(note_id: int, db_path: Path | str = DEFAULT_DB_PATH) -> bool:
    """Archive a note, automatically clearing is_pinned so it leaves pinned lists."""
    initialize_database(db_path)
    now = current_timestamp()
    with open_db(db_path) as conn:
        cur = conn.execute(
            "UPDATE notes SET is_archived = 1, is_pinned = 0, updated_at = ? WHERE id = ?",
            (now, note_id),
        )
        return cur.rowcount > 0


def unarchive_note(note_id: int, db_path: Path | str = DEFAULT_DB_PATH) -> bool:
    """Restore an archived note back to the active list."""
    initialize_database(db_path)
    now = current_timestamp()
    with open_db(db_path) as conn:
        cur = conn.execute(
            "UPDATE notes SET is_archived = 0, updated_at = ? WHERE id = ?",
            (now, note_id),
        )
        return cur.rowcount > 0


def note_word_count(note_id: int, db_path: Path | str = DEFAULT_DB_PATH) -> int | None:
    """Return the total word count of a note's title and content, or None if missing."""
    note = get_note(note_id, db_path=db_path)
    if not note:
        return None
    words = f"{note['title']} {note['content']}".split()
    return len(words)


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
