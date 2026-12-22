# BrainMap — Built-in Mobile-Style Note Application

BrainMap is a lightweight Python + SQLite note application inspired by built-in mobile Notes apps, built with a collaborative GitHub workflow, pre-commit quality gates, and GitHub Actions CI.

## Features

- Create, edit, list, search, pin/unpin, and delete notes stored in SQLite (`brainmap/database.py`, `brainmap/notes.py`)
- Organize notes by folders (`Notes`, `Work`, `Personal`, etc.)
- Pinned notes stay sorted at the top of the list
- Clean mobile-style CLI (`main.py`) with `add`, `list`, `search`, `pin`, `delete`, `stats`, and `demo` commands

## Quick Start

```bash
git clone https://github.com/badris0620-cyber/bm2.git
cd bm2
git config core.hooksPath .githooks
python main.py ui
```

## UI & CLI Usage

```bash
# Launch the Planner & Notes UI
python main.py ui

# Or use the CLI directly
python main.py demo
python main.py add "Study Plan" "Finish Git workflow mini project" --folder Work --pin
python main.py list
python main.py search "workflow"
python main.py stats
```

## Pre-Commit Quality Gate

The repository includes `.githooks/pre-commit`, which automatically blocks invalid commits containing:
- Unresolved merge conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`)
- Forbidden debug statements (`pdb` set-trace, `breakpoint`) and blocked commit markers
- Python syntax errors (`python -B -m py_compile`)

## Continuous Integration (GitHub Actions)

`.github/workflows/ci.yml` runs on every `push` and `pull_request` to `main`:
1. Compiles all Python modules (`python -m compileall -q .`)
2. Validates the pre-commit hook script (`bash -n .githooks/pre-commit`)
3. Runs the full unit test suite (`python -m unittest discover -s tests -v`)

## Collaborative Team Workflow

1. Create a feature branch from `main` (`git checkout -b feature/<name>`)
2. Implement changes and verify tests pass
3. Push the branch and open a Pull Request against `main`
4. Teammate reviews the PR and adds review comments
5. Address review comments, push updates, verify CI passes, and merge into `main`
