"""Export and backup utilities for BrainMap notes (JSON and Markdown)."""

import json
from pathlib import Path

from brainmap import notes
from brainmap.database import DEFAULT_DB_PATH


def export_notes_json(
    output_path: Path | str,
    folder: str | None = None,
    db_path: Path | str = DEFAULT_DB_PATH,
) -> Path:
    """Export notes to a formatted JSON backup file."""
    target = Path(output_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    items = notes.list_notes(folder=folder, db_path=db_path)
    target.write_text(json.dumps(items, indent=2), encoding="utf-8")
    return target


def export_notes_markdown(
    output_path: Path | str,
    folder: str | None = None,
    db_path: Path | str = DEFAULT_DB_PATH,
) -> Path:
    """Export notes to a single readable Markdown document."""
    target = Path(output_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    items = notes.list_notes(folder=folder, db_path=db_path)
    lines = ["# BrainMap Notes Export", ""]
    for item in items:
        pin = " [Pinned]" if item.get("is_pinned") else ""
        tags = f" | Tags: `{item['tags']}`" if item.get("tags") else ""
        lines.append(f"## {item['title']}{pin}")
        lines.append(f"*Folder: {item['folder']}{tags} | Updated: {item['updated_at']}*")
        lines.append("")
        lines.append(item.get("content", ""))
        lines.append("")
        lines.append("---")
        lines.append("")
    target.write_text("\n".join(lines), encoding="utf-8")
    return target
