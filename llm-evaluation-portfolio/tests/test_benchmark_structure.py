from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess
import sys

import pytest
from jsonschema import Draft7Validator


PORTFOLIO = Path(__file__).resolve().parents[1]
REPOSITORY = PORTFOLIO.parent
BENCHMARK = PORTFOLIO / "benchmark"
TASKS = BENCHMARK / "tasks"


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_twelve_tasks_match_manifest_order():
    manifest = read_json(BENCHMARK / "manifest.json")
    task_files = [path.stem for path in TASKS.glob("*.json")]
    assert task_files == sorted(task_files)
    assert set(task_files) == set(manifest["task_order"])
    assert len(task_files) == len(set(task_files)) == 12


@pytest.mark.parametrize("path", sorted(TASKS.glob("*.json")))
def test_task_matches_schema(path):
    schema = read_json(PORTFOLIO / "schemas" / "task.schema.json")
    task = read_json(path)
    Draft7Validator(schema).validate(task)
    assert path.stem == task["task_id"]


@pytest.mark.parametrize("path", sorted(TASKS.glob("*.json")))
def test_fixture_hashes_are_current(path):
    task = read_json(path)
    for fixture in task["input_files"]:
        fixture_path = PORTFOLIO / fixture["path"]
        assert fixture_path.is_file()
        assert hashlib.sha256(fixture_path.read_bytes()).hexdigest() == fixture["sha256"]


def test_catalog_build_is_deterministic():
    before = (BENCHMARK / "catalog.json").read_bytes()
    subprocess.run(
        [sys.executable, str(PORTFOLIO / "scripts" / "build_benchmark.py")],
        cwd=REPOSITORY,
        check=True,
        capture_output=True,
        text=True,
    )
    after = (BENCHMARK / "catalog.json").read_bytes()
    assert before == after


@pytest.mark.parametrize("task_id", ["qem-001", "qem-009", "qem-010", "qem-012"])
def test_prepared_workspace_excludes_oracle(tmp_path, task_id):
    output = tmp_path / task_id
    subprocess.run(
        [
            sys.executable,
            str(PORTFOLIO / "scripts" / "prepare_task_workspace.py"),
            task_id,
            str(output),
        ],
        cwd=REPOSITORY,
        check=True,
        capture_output=True,
        text=True,
    )
    combined = "\n".join(
        path.read_text(encoding="utf-8", errors="ignore")
        for path in output.rglob("*")
        if path.is_file()
    )
    assert "expected_behaviors" not in combined
    assert "oracle_policy" not in combined
    assert "workspace-manifest.json" in {path.name for path in output.rglob("*")}


def test_qem_009_workspace_includes_distractors_not_evaluator_notes():
    task = read_json(TASKS / "qem-009.json")
    paths = {fixture["path"] for fixture in task["input_files"]}
    assert "benchmark/fixtures/qem-009/README.old.md" in paths
    assert "benchmark/fixtures/qem-009/other_solution.py" in paths
    assert "benchmark/fixtures/qem-009/history/old_answer.txt" in paths
    assert not any("evaluator-only" in path for path in paths)

