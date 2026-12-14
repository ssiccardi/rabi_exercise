#!/usr/bin/env python3
"""Calculate human-to-judge and repeat-pass agreement from JSON annotations."""

from __future__ import annotations

import argparse
from collections import Counter
import json
import math
from pathlib import Path
from typing import Iterable, Optional, Sequence

from jsonschema import Draft7Validator


CRITERIA = (
    "correctness",
    "precision",
    "verification",
    "completeness",
    "beyond_prompt",
    "critical_thinking",
)


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def normalize_score(annotation: dict) -> Optional[float]:
    scores = [annotation["scores"][key] for key in CRITERIA]
    numeric = [score for score in scores if score != "N/A"]
    if not numeric:
        return None
    return 100.0 * sum(numeric) / (4.0 * len(numeric))


def annotation_key(annotation: dict) -> tuple:
    return (
        annotation["benchmark_version"],
        annotation["task_id"],
        annotation["run_id"],
    )


def pair_annotations(left: Sequence[dict], right: Sequence[dict]) -> list[tuple[dict, dict]]:
    right_by_key = {annotation_key(item): item for item in right}
    return [
        (item, right_by_key[annotation_key(item)])
        for item in left
        if annotation_key(item) in right_by_key
    ]


def safe_corr(xs: Sequence[float], ys: Sequence[float], rank: bool = False) -> Optional[float]:
    if len(xs) < 2:
        return None
    if rank:
        xs = average_ranks(xs)
        ys = average_ranks(ys)
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    numerator = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    dx = sum((x - mx) ** 2 for x in xs)
    dy = sum((y - my) ** 2 for y in ys)
    if dx == 0 or dy == 0:
        return None
    return numerator / math.sqrt(dx * dy)


def average_ranks(values: Sequence[float]) -> list[float]:
    indexed = sorted(enumerate(values), key=lambda item: item[1])
    ranks = [0.0] * len(values)
    start = 0
    while start < len(indexed):
        end = start + 1
        while end < len(indexed) and indexed[end][1] == indexed[start][1]:
            end += 1
        rank = (start + 1 + end) / 2.0
        for position in range(start, end):
            ranks[indexed[position][0]] = rank
        start = end
    return ranks


def weighted_kappa(xs: Sequence[int], ys: Sequence[int]) -> Optional[float]:
    if not xs or len(xs) != len(ys):
        return None
    labels = sorted(set(xs) | set(ys))
    if len(labels) < 2:
        return None
    if min(labels) < 0 or max(labels) > 4:
        return None
    observed = [[0 for _ in labels] for _ in labels]
    position = {label: index for index, label in enumerate(labels)}
    for x, y in zip(xs, ys):
        observed[position[x]][position[y]] += 1
    total = float(len(xs))
    row = [sum(row_values) for row_values in observed]
    column = [sum(observed[i][j] for i in range(len(labels))) for j in range(len(labels))]
    observed_agreement = 0.0
    expected_agreement = 0.0
    for i, label_i in enumerate(labels):
        for j, label_j in enumerate(labels):
            weight = 1.0 - ((label_i - label_j) / 4.0) ** 2
            observed_agreement += weight * observed[i][j] / total
            expected_agreement += weight * (row[i] * column[j]) / (total * total)
    if expected_agreement == 1:
        return None
    return (observed_agreement - expected_agreement) / (1.0 - expected_agreement)


def criterion_metrics(pairs: Sequence[tuple[dict, dict]], criterion: str) -> dict:
    filtered = [
        (left["scores"][criterion], right["scores"][criterion])
        for left, right in pairs
        if left["scores"][criterion] != "N/A" and right["scores"][criterion] != "N/A"
    ]
    if not filtered:
        return {
            "n": 0,
            "exact_agreement": None,
            "within_one": None,
            "weighted_kappa": None,
            "mean_absolute_difference": None,
            "mean_signed_difference": None,
        }
    xs, ys = zip(*filtered)
    differences = [right - left for left, right in xs.__class__(filtered)]
    return {
        "n": len(filtered),
        "exact_agreement": sum(left == right for left, right in filtered) / len(filtered),
        "within_one": sum(abs(left - right) <= 1 for left, right in filtered) / len(filtered),
        "weighted_kappa": weighted_kappa(xs, ys),
        "mean_absolute_difference": sum(abs(value) for value in differences) / len(differences),
        "mean_signed_difference": sum(differences) / len(differences),
    }


def critical_error_metrics(pairs: Sequence[tuple[dict, dict]]) -> dict:
    flags = [f"CE{number}" for number in range(1, 6)]
    by_flag = {}
    for flag in flags:
        matrix = Counter(
            (flag in left["critical_errors"], flag in right["critical_errors"])
            for left, right in pairs
        )
        denominator = sum(matrix.values())
        by_flag[flag] = {
            "human_only": matrix[(True, False)],
            "judge_only": matrix[(False, True)],
            "both": matrix[(True, True)],
            "neither": matrix[(False, False)],
            "exact_agreement": (
                (matrix[(True, True)] + matrix[(False, False)]) / denominator
                if denominator
                else None
            ),
        }
    return by_flag


def analyze(left: Sequence[dict], right: Sequence[dict], left_name: str, right_name: str) -> dict:
    pairs = pair_annotations(left, right)
    task_scores = [
        (normalize_score(left_item), normalize_score(right_item))
        for left_item, right_item in pairs
    ]
    task_scores = [(left_score, right_score) for left_score, right_score in task_scores
                   if left_score is not None and right_score is not None]
    xs = [item[0] for item in task_scores]
    ys = [item[1] for item in task_scores]
    deltas = [right - left for left, right in task_scores]
    return {
        "left": left_name,
        "right": right_name,
        "matched_annotations": len(pairs),
        "criteria": {
            criterion: criterion_metrics(pairs, criterion)
            for criterion in CRITERIA
        },
        "normalized_task_score": {
            "n": len(task_scores),
            "pearson": safe_corr(xs, ys),
            "spearman": safe_corr(xs, ys, rank=True),
            "mean_absolute_error": (
                sum(abs(value) for value in deltas) / len(deltas) if deltas else None
            ),
            "mean_signed_difference": sum(deltas) / len(deltas) if deltas else None,
            "rmse": (
                math.sqrt(sum(value * value for value in deltas) / len(deltas))
                if deltas
                else None
            ),
        },
        "critical_errors": critical_error_metrics(pairs),
    }


def load_annotations(directory: Path, validator: Draft7Validator) -> dict[str, list[dict]]:
    by_reviewer = {}
    for path in sorted(directory.glob("*.json")):
        annotation = read_json(path)
        validator.validate(annotation)
        by_reviewer.setdefault(annotation["reviewer_id"], []).append(annotation)
    return by_reviewer


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("annotation_directory", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--human", required=True)
    parser.add_argument("--reviewers", nargs="+", required=True)
    args = parser.parse_args()

    schema_path = Path(__file__).resolve().parents[1] / "schemas" / "annotation.schema.json"
    validator = Draft7Validator(read_json(schema_path))
    annotations = load_annotations(args.annotation_directory, validator)
    if args.human not in annotations:
        parser.error(f"human reviewer not found: {args.human}")
    comparisons = []
    for reviewer in args.reviewers:
        if reviewer not in annotations:
            parser.error(f"reviewer not found: {reviewer}")
        comparisons.append(analyze(annotations[args.human], annotations[reviewer],
                                   args.human, reviewer))
    result = {
        "analysis": "human_to_evaluator_agreement",
        "comparison_type": "single-human reference; not inter-reviewer agreement",
        "comparisons": comparisons,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

