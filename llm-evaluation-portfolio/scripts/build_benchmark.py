#!/usr/bin/env python3
"""Validate task files, refresh fixture hashes, and write the benchmark catalog."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

from jsonschema import Draft7Validator


PORTFOLIO = Path(__file__).resolve().parents[1]
REPOSITORY = PORTFOLIO.parent
BENCHMARK = PORTFOLIO / "benchmark"
TASKS = BENCHMARK / "tasks"
SCHEMAS = PORTFOLIO / "schemas"
CATALOG = BENCHMARK / "catalog.json"


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    manifest = read_json(BENCHMARK / "manifest.json")
    schema = read_json(SCHEMAS / "task.schema.json")
    validator = Draft7Validator(schema)
    tasks = []
    seen = set()
    errors = []

    expected_order = manifest["task_order"]
    for path in sorted(TASKS.glob("*.json")):
        task = read_json(path)
        task_id = task.get("task_id")
        if task_id in seen:
            errors.append(f"duplicate task_id: {task_id}")
        seen.add(task_id)

        for fixture in task.get("input_files", []):
            fixture_path = PORTFOLIO / fixture["path"]
            if not fixture_path.is_file():
                errors.append(f"{task_id}: missing fixture {fixture['path']}")
                continue
            fixture["sha256"] = sha256(fixture_path)

        path.write_text(json.dumps(task, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        for error in sorted(validator.iter_errors(task), key=lambda item: list(item.path)):
            location = ".".join(str(part) for part in error.path) or "<root>"
            errors.append(f"{task_id}: {location}: {error.message}")
        tasks.append(task)

    task_map = {task["task_id"]: task for task in tasks}
    if set(expected_order) != seen:
        errors.append(
            f"manifest task_order mismatch: missing={sorted(seen - set(expected_order))}, "
            f"extra={sorted(set(expected_order) - seen)}"
        )
    if len(expected_order) != len(set(expected_order)):
        errors.append("manifest task_order contains duplicates")

    for task in tasks:
        expected_ids = [item["id"] for item in task["expected_behaviors"]]
        if len(expected_ids) != len(set(expected_ids)):
            errors.append(f"{task['task_id']}: duplicate expected behavior ID")

    if errors:
        print("Benchmark validation failed:", file=sys.stderr)
        for error in errors:
            print(f" - {error}", file=sys.stderr)
        return 1

    catalog = {
        "benchmark_id": manifest["benchmark_id"],
        "benchmark_version": manifest["benchmark_version"],
        "task_count": len(tasks),
        "source_manifest": "../provenance/legacy-manifest.json",
        "tasks": [task_map[task_id] for task_id in expected_order],
    }
    CATALOG.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(
        f"Validated {len(tasks)} tasks and wrote "
        f"{CATALOG.relative_to(REPOSITORY)}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

