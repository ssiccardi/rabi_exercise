from __future__ import annotations

import json
from pathlib import Path

import pytest

from analysis_import import agreement


PORTFOLIO = Path(__file__).resolve().parents[1]


def annotation(reviewer, task, scores, critical=None):
    return {
        "annotation_id": f"{reviewer}-{task}",
        "benchmark_version": "0.1.0",
        "task_id": task,
        "run_id": f"run-{task}",
        "reviewer_id": reviewer,
        "pass_number": 1,
        "model_hidden": True,
        "started_at": "2026-12-14T12:00:00+00:00",
        "completed_at": "2026-12-14T12:05:00+00:00",
        "scores": dict(zip(agreement.CRITERIA, scores)),
        "critical_errors": critical or [],
        "evidence": [
            {
                "type": "execution",
                "location": "test-output.txt",
                "summary": "Synthetic analysis test.",
                "basis": "reproduced",
            }
        ],
        "confidence": "high",
        "abstain_reasons": [],
        "rationale": "Synthetic test record.",
    }


def test_agreement_metrics_handle_exact_and_near_matches():
    human = [
        annotation("human", "qem-001", [4, 3, 2, 4, 1, 3]),
        annotation("human", "qem-002", [1, 2, 1, 3, 2, 1], ["CE1"]),
    ]
    judge = [
        annotation("judge", "qem-001", [4, 3, 3, 4, 1, 3]),
        annotation("judge", "qem-002", [1, 2, 2, 3, 2, 2], ["CE1"]),
    ]
    result = agreement.analyze(human, judge, "human", "judge")
    assert result["matched_annotations"] == 2
    assert result["criteria"]["correctness"]["exact_agreement"] == 1.0
    assert result["criteria"]["verification"]["within_one"] == 1.0
    assert result["criteria"]["critical_thinking"]["mean_signed_difference"] == 0.5
    assert result["critical_errors"]["CE1"]["both"] == 1
    assert result["normalized_task_score"]["mean_absolute_error"] == pytest.approx(6.25)


def test_weighted_kappa_allows_ordinal_scores():
    assert agreement.weighted_kappa([0, 1, 2, 3, 4], [0, 1, 2, 3, 4]) == 1.0
    assert agreement.weighted_kappa([1, 1], [1, 1]) is None


def test_correlations_are_null_for_constant_data():
    assert agreement.safe_corr([1.0, 1.0], [1.0, 2.0]) is None
    assert agreement.safe_corr([1.0, 2.0], [1.0, 2.0]) == 1.0


def test_template_is_valid_json():
    json.loads((PORTFOLIO / "rubric" / "annotation-template.json").read_text(encoding="utf-8"))

