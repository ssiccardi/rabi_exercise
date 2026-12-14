#!/usr/bin/env python3
"""Create a reproducible manifest of the historical benchmark source files."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess
import sys


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
OUTPUT = REPOSITORY_ROOT / "llm-evaluation-portfolio" / "provenance" / "legacy-manifest.json"

ROOT_FILES = {
    "definitions.txt",
    "model.py",
    "readme.md",
    "model_comparison.md",
    "model_comparison.pdf",
}

SOURCE_DIRECTORIES = (
    "haiku45",
    "haiku45b",
    "opus55",
    "paper1projecthaiku",
    "paper1projectopus",
)

EXCLUDED_SUFFIXES = {".pyc"}
EXCLUDED_PARTS = {"__pycache__", ".hypothesis", ".pytest_cache"}


def git(*arguments: str) -> str:
    completed = subprocess.run(
        ["git", *arguments],
        cwd=REPOSITORY_ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return completed.stdout.rstrip("\n")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def selected_source_path(path: str) -> bool:
    candidate = Path(path)
    return path in ROOT_FILES or candidate.parts[0] in SOURCE_DIRECTORIES


def excluded(path: str) -> bool:
    candidate = Path(path)
    return candidate.suffix.lower() in EXCLUDED_SUFFIXES or bool(
        EXCLUDED_PARTS.intersection(candidate.parts)
    )


def main() -> int:
    source_commit = git("rev-parse", "HEAD")
    tracked = git("ls-files", "-z").split("\0")
    paths = sorted(
        path for path in tracked if path and selected_source_path(path) and not excluded(path)
    )

    entries = []
    for relative in paths:
        path = REPOSITORY_ROOT / relative
        entries.append(
            {
                "path": relative.replace("\\", "/"),
                "bytes": path.stat().st_size,
                "sha256": sha256(path),
                "source_commit": git("log", "-1", "--format=%H", "--", relative),
                "classification": "legacy",
            }
        )

    manifest = {
        "schema_version": 1,
        "repository": "ssiccardi/rabi_exercise",
        "source_commit": source_commit,
        "source_commit_time": git("show", "-s", "--format=%cI", source_commit),
        "generated_from": "tracked files at source_commit",
        "file_count": len(entries),
        "sha256_algorithm": "sha256",
        "files": entries,
    }

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(manifest, indent=2, sort_keys=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(entries)} entries to {OUTPUT.relative_to(REPOSITORY_ROOT)}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except subprocess.CalledProcessError as error:
        print(error.stderr or error, file=sys.stderr)
        raise SystemExit(error.returncode)

