#!/usr/bin/env python3
"""Copy one benchmark prompt and only candidate-visible fixtures to a fresh folder."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import shutil


PORTFOLIO = Path(__file__).resolve().parents[1]
TASKS = PORTFOLIO / "benchmark" / "tasks"


def sha256(path: Path) -> str:
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    return digest


def destination_for(task_id: str, source: Path) -> Path:
    marker = Path("benchmark") / "fixtures" / task_id
    source_relative = source.relative_to(PORTFOLIO)
    try:
        return source_relative.relative_to(marker)
    except ValueError:
        return Path(source.name)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("task_id")
    parser.add_argument("output", type=Path)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    task_path = TASKS / f"{args.task_id}.json"
    if not task_path.is_file():
        parser.error(f"unknown task_id: {args.task_id}")
    task = json.loads(task_path.read_text(encoding="utf-8"))

    output = args.output.resolve()
    if output.exists():
        if not args.force:
            parser.error(f"output already exists: {output}")
        shutil.rmtree(output)
    output.mkdir(parents=True)

    (output / "prompt.txt").write_text(task["prompt"].rstrip() + "\n", encoding="utf-8")
    copied = []
    for fixture in task["input_files"]:
        if not fixture["candidate_visible"]:
            continue
        source = PORTFOLIO / fixture["path"]
        actual_hash = sha256(source)
        if actual_hash != fixture["sha256"]:
            raise RuntimeError(f"fixture hash mismatch: {fixture['path']}")
        destination = output / destination_for(task["task_id"], source)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
        copied.append(
            {
                "path": destination.relative_to(output).as_posix(),
                "sha256": actual_hash,
            }
        )

    (output / "workspace-manifest.json").write_text(
        json.dumps(
            {
                "task_id": task["task_id"],
                "task_version": task["version"],
                "provenance_class": task["provenance_class"],
                "candidate_files": copied,
                "network_allowed": task["runner"]["network_allowed"],
                "legacy_answers_visible": False,
                "git_history_visible": False,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    print(f"Prepared {task['task_id']} in {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

