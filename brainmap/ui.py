"""Local HTTP server and browser launcher for the BrainMap UI."""

from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
from urllib.parse import parse_qs, unquote, urlparse
import webbrowser

from brainmap import exporter, notes
from brainmap.database import DEFAULT_DB_PATH, initialize_database
from brainmap.ui_page import UI_HTML


def _enrich_note(note: dict) -> dict:
    """Attach computed word_count to a note dictionary."""
    words = f"{note.get('title', '')} {note.get('content', '')}".split()
    enriched = dict(note)
    enriched["word_count"] = len(words)
    return enriched


def _collect_counts(db_path: Path | str) -> dict:
    """Return active, pinned, archived counts and unique tag list."""
    all_rows = notes.list_notes(include_archived=True, db_path=db_path)
    active = [n for n in all_rows if not n.get("is_archived")]
    pinned = [n for n in active if n.get("is_pinned")]
    archived = [n for n in all_rows if n.get("is_archived")]

    tags_set: set[str] = set()
    for row in active:
        for t in (row.get("tags") or "").split(","):
            clean = t.strip().lower()
            if clean:
                tags_set.add(clean)

    return {
        "all": len(active),
        "pinned": len(pinned),
        "archived": len(archived),
        "tags": sorted(tags_set),
    }


def query_notes_payload(query: dict[str, list[str]], db_path: Path | str) -> dict:
    """Filter notes and compute summary counts for GET /api/notes."""
    view = (query.get("view") or ["all"])[0]
    folder = (query.get("folder") or [None])[0]
    tag = (query.get("tag") or [None])[0]
    search = (query.get("q") or [""])[0].strip()

    if search:
        items = notes.search_notes(search, db_path=db_path)
        if view == "archived":
            items = [n for n in items if n.get("is_archived")]
        else:
            items = [n for n in items if not n.get("is_archived")]
        if view == "pinned":
            items = [n for n in items if n.get("is_pinned")]
        if folder:
            items = [n for n in items if n.get("folder") == folder]
    elif tag:
        items = notes.filter_by_tag(tag, db_path=db_path)
        if folder:
            items = [n for n in items if n.get("folder") == folder]
    elif view == "archived":
        items = [n for n in notes.list_notes(include_archived=True, db_path=db_path) if n.get("is_archived")]
    elif view == "pinned":
        items = [n for n in notes.list_notes(folder=folder, db_path=db_path) if n.get("is_pinned")]
    else:
        items = notes.list_notes(folder=folder, db_path=db_path)

    return {
        "notes": [_enrich_note(n) for n in items],
        "counts": _collect_counts(db_path),
    }


def _parse_note_id(segment: str) -> int | None:
    """Parse a positive integer note ID from a URL path segment."""
    try:
        val = int(segment)
        return val if val > 0 else None
    except ValueError:
        return None


def make_handler(db_path: Path | str):
    """Build a request handler bound to the target SQLite database path."""

    class BrainMapHandler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args) -> None:
            return

        def _send_json(self, status: int, payload: dict) -> None:
            body = json.dumps(payload).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def _send_bytes(self, status: int, content_type: str, data: bytes, filename: str | None = None) -> None:
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(data)))
            if filename:
                self.send_header("Content-Disposition", f'attachment; filename="{filename}"')
            self.end_headers()
            self.wfile.write(data)

        def _read_json(self) -> dict:
            length = int(self.headers.get("Content-Length") or 0)
            if length <= 0:
                return {}
            raw = self.rfile.read(length).decode("utf-8")
            return json.loads(raw) if raw else {}

        def do_GET(self) -> None:
            parsed = urlparse(self.path)
            if parsed.path == "/":
                self._send_bytes(HTTPStatus.OK, "text/html; charset=utf-8", UI_HTML.encode("utf-8"))
                return

            if parsed.path == "/api/notes":
                query = parse_qs(parsed.query)
                self._send_json(HTTPStatus.OK, query_notes_payload(query, db_path))
                return

            if parsed.path == "/api/export":
                query = parse_qs(parsed.query)
                fmt = (query.get("format") or ["json"])[0]
                with tempfile.TemporaryDirectory() as tmp:
                    if fmt == "md":
                        out = exporter.export_notes_markdown(Path(tmp) / "brainmap_notes.md", db_path=db_path)
                        self._send_bytes(HTTPStatus.OK, "text/markdown; charset=utf-8", out.read_bytes(), "brainmap_notes.md")
                    else:
                        out = exporter.export_notes_json(Path(tmp) / "brainmap_notes.json", db_path=db_path)
                        self._send_bytes(HTTPStatus.OK, "application/json; charset=utf-8", out.read_bytes(), "brainmap_notes.json")
                return

            self._send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})

        def do_POST(self) -> None:
            parsed = urlparse(self.path)
            parts = [p for p in parsed.path.split("/") if p]

            if parsed.path == "/api/notes":
                data = self._read_json()
                note_id = notes.create_note(
                    title=data.get("title", "Untitled"),
                    content=data.get("content", ""),
                    folder=data.get("folder", "Notes"),
                    is_pinned=bool(data.get("is_pinned", False)),
                    tags=data.get("tags", ""),
                    db_path=db_path,
                )
                note = notes.get_note(note_id, db_path=db_path)
                self._send_json(HTTPStatus.CREATED, {"note": _enrich_note(note)})
                return

            if parsed.path == "/api/demo":
                if not notes.list_notes(include_archived=True, db_path=db_path):
                    notes.create_note(
                        "Quick Reminder",
                        "Push feature branch and verify GitHub Actions CI",
                        folder="Work",
                        is_pinned=True,
                        tags="work,ci",
                        db_path=db_path,
                    )
                    notes.create_note(
                        "Shopping List",
                        "Milk, Eggs, Notebooks",
                        folder="Personal",
                        tags="personal",
                        db_path=db_path,
                    )
                self._send_json(HTTPStatus.OK, {"ok": True})
                return

            if len(parts) == 4 and parts[0] == "api" and parts[1] == "notes":
                note_id = _parse_note_id(parts[2])
                if note_id is None:
                    self._send_json(HTTPStatus.BAD_REQUEST, {"error": "Invalid note ID"})
                    return
                action = parts[3]
                if action == "pin":
                    state = notes.toggle_pin(note_id, db_path=db_path)
                    if state is None:
                        self._send_json(HTTPStatus.NOT_FOUND, {"error": "Note not found"})
                        return
                    self._send_json(HTTPStatus.OK, {"is_pinned": state})
                    return
                if action == "archive":
                    if not notes.archive_note(note_id, db_path=db_path):
                        self._send_json(HTTPStatus.NOT_FOUND, {"error": "Note not found"})
                        return
                    self._send_json(HTTPStatus.OK, {"is_archived": True})
                    return
                if action == "unarchive":
                    if not notes.unarchive_note(note_id, db_path=db_path):
                        self._send_json(HTTPStatus.NOT_FOUND, {"error": "Note not found"})
                        return
                    self._send_json(HTTPStatus.OK, {"is_archived": False})
                    return
                if action == "tags":
                    data = self._read_json()
                    raw_tag = str(data.get("tag", "")).strip().lstrip("#").strip()
                    tags = notes.add_tag(note_id, raw_tag, db_path=db_path)
                    if tags is None:
                        self._send_json(HTTPStatus.NOT_FOUND, {"error": "Note not found"})
                        return
                    self._send_json(HTTPStatus.OK, {"tags": tags})
                    return

            self._send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})

        def do_PUT(self) -> None:
            parsed = urlparse(self.path)
            parts = [p for p in parsed.path.split("/") if p]
            if len(parts) == 3 and parts[0] == "api" and parts[1] == "notes":
                note_id = _parse_note_id(parts[2])
                if note_id is None:
                    self._send_json(HTTPStatus.BAD_REQUEST, {"error": "Invalid note ID"})
                    return
                data = self._read_json()
                ok = notes.update_note(
                    note_id,
                    title=data.get("title", ""),
                    content=data.get("content", ""),
                    folder=data.get("folder"),
                    db_path=db_path,
                )
                if not ok:
                    self._send_json(HTTPStatus.NOT_FOUND, {"error": "Note not found"})
                    return
                note = notes.get_note(note_id, db_path=db_path)
                self._send_json(HTTPStatus.OK, {"note": _enrich_note(note)})
                return
            self._send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})

        def do_DELETE(self) -> None:
            parsed = urlparse(self.path)
            parts = [p for p in parsed.path.split("/") if p]
            if len(parts) == 3 and parts[0] == "api" and parts[1] == "notes":
                note_id = _parse_note_id(parts[2])
                if note_id is None:
                    self._send_json(HTTPStatus.BAD_REQUEST, {"error": "Invalid note ID"})
                    return
                if not notes.delete_note(note_id, db_path=db_path):
                    self._send_json(HTTPStatus.NOT_FOUND, {"error": "Note not found"})
                    return
                self._send_json(HTTPStatus.OK, {"deleted": True})
                return
            if len(parts) == 5 and parts[0] == "api" and parts[1] == "notes" and parts[3] == "tags":
                note_id = _parse_note_id(parts[2])
                if note_id is None:
                    self._send_json(HTTPStatus.BAD_REQUEST, {"error": "Invalid note ID"})
                    return
                tag = unquote(parts[4])
                tags = notes.remove_tag(note_id, tag, db_path=db_path)
                if tags is None:
                    self._send_json(HTTPStatus.NOT_FOUND, {"error": "Note not found"})
                    return
                self._send_json(HTTPStatus.OK, {"tags": tags})
                return
            self._send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})

    return BrainMapHandler


def create_server(host: str = "127.0.0.1", port: int = 8765, db_path: Path | str = DEFAULT_DB_PATH) -> ThreadingHTTPServer:
    """Create and initialize the BrainMap HTTP UI server."""
    initialize_database(db_path)
    return ThreadingHTTPServer((host, port), make_handler(db_path))


def _open_app_window(url: str) -> None:
    """Open the BrainMap UI in a standalone browser app window if available, else default browser."""
    for exe in (
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    ):
        if Path(exe).exists():
            subprocess.Popen([exe, f"--app={url}"])
            return
    for cmd in ("msedge", "google-chrome", "chromium"):
        if shutil.which(cmd):
            subprocess.Popen([cmd, f"--app={url}"])
            return
    webbrowser.open(url)


def launch_ui(port: int = 8765, db_path: Path | str = DEFAULT_DB_PATH, open_browser: bool = True) -> None:
    """Start the BrainMap UI server and block until interrupted."""
    server = create_server(port=port, db_path=db_path)
    actual_port = server.server_address[1]
    url = f"http://127.0.0.1:{actual_port}/"
    print(f"BrainMap UI running at {url} (Press Ctrl+C to stop)")
    if open_browser:
        _open_app_window(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nBrainMap UI stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    launch_ui()
