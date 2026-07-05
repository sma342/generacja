from __future__ import annotations

import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IGNORED_DIRS = {".git", "__pycache__", ".pytest_cache", ".venv", "venv"}


def build_snapshot(root: Path) -> dict[str, tuple[int, int]]:
    snapshot: dict[str, tuple[int, int]] = {}
    for current_root, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in IGNORED_DIRS]
        for name in files:
            path = Path(current_root) / name
            try:
                stat = path.stat()
            except OSError:
                continue
            rel = str(path.relative_to(root)).replace('\\', '/')
            snapshot[rel] = (int(stat.st_mtime_ns), stat.st_size)
    return snapshot


def run_git(args: list[str]) -> None:
    subprocess.run(["git", *args], cwd=ROOT, check=False, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)


def main() -> None:
    if not (ROOT / ".git").exists():
        run_git(["init"])
        run_git(["checkout", "-b", "main"])
    run_git(["config", "user.name", "Copilot"])
    run_git(["config", "user.email", "copilot@example.com"])

    snapshot = build_snapshot(ROOT)
    print("Auto-commit watcher started")
    while True:
        time.sleep(3)
        new_snapshot = build_snapshot(ROOT)
        if new_snapshot != snapshot:
            snapshot = new_snapshot
            print("Changes detected; committing...")
            run_git(["add", "."])
            result = subprocess.run(["git", "commit", "-m", "chore: auto commit"], cwd=ROOT, capture_output=True, text=True)
            if result.returncode == 0:
                print("Commit created")
            else:
                if "nothing to commit" in result.stdout.lower() or "nothing to commit" in result.stderr.lower():
                    print("Nothing to commit")
                else:
                    print(result.stdout)
                    print(result.stderr)


if __name__ == "__main__":
    main()
