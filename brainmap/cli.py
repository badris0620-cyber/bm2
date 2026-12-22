"""Command-line interface for BrainMap mobile-style Notes app."""

import argparse
from pathlib import Path

from brainmap import exporter, notes, ui
from brainmap.database import DEFAULT_DB_PATH


def format_note_line(note: dict) -> str:
    """Format a note record as a compact mobile-list summary line."""
    pin_badge = "[PIN] " if note["is_pinned"] else ""
    preview = note["content"].replace("\n", " ").strip()
    if len(preview) > 48:
        preview = preview[:45] + "..."
    return f"#{note['id']} {pin_badge}[{note['folder']}] {note['title']} — {preview}"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="brainmap",
        description="BrainMap: Built-in mobile-style note application.",
    )
    parser.add_argument(
        "--db",
        type=Path,
        default=DEFAULT_DB_PATH,
        help="Optional path to SQLite notes database.",
    )
    sub = parser.add_subparsers(dest="command")

    add_cmd = sub.add_parser("add", help="Create a new note")
    add_cmd.add_argument("title", help="Note title")
    add_cmd.add_argument("content", nargs="?", default="", help="Note body")
    add_cmd.add_argument("--folder", default="Notes", help="Folder name")
    add_cmd.add_argument("--pin", action="store_true", help="Pin note to top")

    list_cmd = sub.add_parser("list", help="List all notes")
    list_cmd.add_argument("--folder", help="Filter by folder")

    search_cmd = sub.add_parser("search", help="Search notes by keyword")
    search_cmd.add_argument("query", help="Search text")

    pin_cmd = sub.add_parser("pin", help="Toggle pin state for a note")
    pin_cmd.add_argument("note_id", type=int, help="Note ID")

    del_cmd = sub.add_parser("delete", help="Delete a note")
    del_cmd.add_argument("note_id", type=int, help="Note ID")

    sub.add_parser("stats", help="Show note counts by folder")
    sub.add_parser("demo", help="Seed sample mobile notes if empty and list them")

    exp_cmd = sub.add_parser("export", help="Export notes to JSON or Markdown")
    exp_cmd.add_argument("output", type=Path, help="Output file path")
    exp_cmd.add_argument("--format", choices=["json", "md"], default="json", help="Export format")
    exp_cmd.add_argument("--folder", help="Optional folder filter")

    arch_cmd = sub.add_parser("archive", help="Archive a note by ID")
    arch_cmd.add_argument("note_id", type=int, help="Note ID")

    wc_cmd = sub.add_parser("wordcount", help="Show word count for a note")
    wc_cmd.add_argument("note_id", type=int, help="Note ID")

    ui_cmd = sub.add_parser("ui", help="Launch the BrainMap web/desktop Planner UI")
    ui_cmd.add_argument("--port", type=int, default=8765, help="Local port (default: 8765)")
    ui_cmd.add_argument("--no-browser", action="store_true", help="Start server without opening browser")
    return parser


def run_cli(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    db = args.db

    if args.command == "add":
        note_id = notes.create_note(
            title=args.title,
            content=args.content,
            folder=args.folder,
            is_pinned=args.pin,
            db_path=db,
        )
        print(f"Created note #{note_id}")
        return 0

    if args.command == "list":
        items = notes.list_notes(folder=args.folder, db_path=db)
        if not items:
            print("No notes found.")
        for item in items:
            print(format_note_line(item))
        return 0

    if args.command == "search":
        items = notes.search_notes(args.query, db_path=db)
        if not items:
            print("No matching notes.")
        for item in items:
            print(format_note_line(item))
        return 0

    if args.command == "pin":
        state = notes.toggle_pin(args.note_id, db_path=db)
        if state is None:
            print(f"Note #{args.note_id} not found.")
            return 1
        print(f"Note #{args.note_id} {'pinned' if state else 'unpinned'}.")
        return 0

    if args.command == "delete":
        if notes.delete_note(args.note_id, db_path=db):
            print(f"Deleted note #{args.note_id}.")
            return 0
        print(f"Note #{args.note_id} not found.")
        return 1

    if args.command == "stats":
        items = notes.list_notes(db_path=db)
        pinned = sum(1 for n in items if n["is_pinned"])
        print(f"Total notes: {len(items)} (Pinned: {pinned})")
        return 0

    if args.command == "demo":
        if not notes.list_notes(db_path=db):
            notes.create_note(
                "Quick Reminder",
                "Push feature branch and verify GitHub Actions CI",
                folder="Work",
                is_pinned=True,
                db_path=db,
            )
            notes.create_note(
                "Shopping List",
                "Milk, Eggs, Notebooks",
                folder="Personal",
                db_path=db,
            )
        for item in notes.list_notes(db_path=db):
            print(format_note_line(item))
        return 0

    if args.command == "export":
        if args.format == "md":
            out_file = exporter.export_notes_markdown(args.output, folder=args.folder, db_path=db)
        else:
            out_file = exporter.export_notes_json(args.output, folder=args.folder, db_path=db)
        print(f"Exported notes to {out_file}")
        return 0

    if args.command == "archive":
        if notes.archive_note(args.note_id, db_path=db):
            print(f"Archived note #{args.note_id}.")
            return 0
        print(f"Note #{args.note_id} not found.")
        return 1

    if args.command == "wordcount":
        count = notes.note_word_count(args.note_id, db_path=db)
        if count is None:
            print(f"Note #{args.note_id} not found.")
            return 1
        print(f"Note #{args.note_id} word count: {count}")
        return 0

    if args.command == "ui":
        ui.launch_ui(port=args.port, db_path=db, open_browser=not args.no_browser)
        return 0

    parser.print_help()
    return 0
