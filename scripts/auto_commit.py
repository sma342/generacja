from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path


def run(cmd: list[str], cwd: Path) -> str:
    completed = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, check=False)
    if completed.returncode != 0:
        raise RuntimeError(f"Command failed: {' '.join(cmd)}\nSTDOUT:\n{completed.stdout}\nSTDERR:\n{completed.stderr}")
    return completed.stdout.strip()


def push_to_github(root: Path, branch: str, remote: str) -> None:
    gh_cli = shutil.which("gh")
    if gh_cli:
        if remote:
            run(["git", "remote", "add", "origin", remote], root)
        run(["gh", "repo", "create", "--source=.", "--remote=origin", "--push", "--public"], root)
    else:
        run(["git", "remote", "add", "origin", remote], root)
        run(["git", "push", "-u", "origin", branch], root)


def main() -> None:
    parser = argparse.ArgumentParser(description="Initialize git repo, commit, and optionally push")
    parser.add_argument("--message", default="chore: auto commit")
    parser.add_argument("--remote", default="")
    parser.add_argument("--branch", default="main")
    args = parser.parse_args()

    root = Path(__file__).resolve().parents[1]
    if not (root / ".git").exists():
        run(["git", "init"], root)
        run(["git", "checkout", "-b", args.branch], root)
    else:
        current = run(["git", "branch", "--show-current"], root)
        if not current:
            run(["git", "checkout", "-b", args.branch], root)

    run(["git", "add", "."], root)
    try:
        run(["git", "commit", "-m", args.message], root)
    except RuntimeError as exc:
        if "nothing to commit" in str(exc).lower():
            print("No changes to commit")
            return
        raise

    if args.remote:
        push_to_github(root, args.branch, args.remote)
    else:
        print("Remote not provided; commit created locally")


if __name__ == "__main__":
    main()
