# LLM Evaluation Portfolio

## Purpose

This folder turns the repository's Haiku 4.5 versus Opus 5.5 comparison into a
reproducible portfolio demonstrating evaluation skills. The portfolio will preserve the
historical study, but will not present that study as a clean or uncontaminated benchmark.

The current goal is a **minimum viable portfolio** deliverable in approximately 2-3
working days. Further expansion depends on the quality of the first milestone.

## Minimum deliverables

1. One operational rubric and annotation guide.
2. One contamination-resistant, adversarial benchmark with approximately 12 items.
3. One grounded-answer or scientific-document evaluation.
4. Human-to-LLM-judge agreement analysis.
   - Only one human reviewer is currently available.
   - Direct inter-reviewer agreement will therefore be reported as not measurable.
   - A delayed self-repeat sample will be used as a consistency check.
5. At least two sanitized MERCI-style decision records showing changes made after
   evaluation.
6. Reproducible scripts, structured results, and a generated portfolio report.

## Source and boundary

The historical experiment remains in the repository root and its model-specific folders:

- `haiku45/` and `haiku45b/`
- `opus55/`
- `paper1projecthaiku/`
- `paper1projectopus/`
- `model_comparison.md` and `model_comparison.pdf`

These artifacts are **legacy development evidence**. New benchmark items, annotations,
metrics, and decisions belong inside this portfolio folder.

## Evaluation principles

- Isolate model runs from historical answers and Git history.
- Distinguish public/development cases from private holdout cases.
- Score only evidence that can be reviewed or reproduced.
- Keep task correctness separate from style and verbosity.
- Use one fixed rubric for every candidate and judge.
- Record every human intervention and model configuration.
- Report failed runs and limitations rather than hiding them.
- Use human annotations as the primary reference for LLM-judge validation.

## Planned layout

| Directory | Purpose |
|---|---|
| `provenance/` | Source inventory, hashes, contamination notes, and data lineage |
| `rubric/` | Scoring rubric, annotations, examples, and calibration guidance |
| `benchmark/` | Adversarial task definitions and reproducible runner manifests |
| `grounded-evaluation/` | Evidence bundles, claims, and citation-grounding evaluation |
| `annotations/` | Human and LLM-judge annotations |
| `analysis/` | Agreement, bias, and sensitivity calculations |
| `decisions/` | Sanitized MERCI-style evaluation-to-change records |
| `results/` | Immutable run outputs and generated metrics |
| `reports/` | Markdown/PDF portfolio report and reproduction notes |
| `schemas/` | JSON Schemas for tasks, runs, annotations, and decision records |
| `scripts/` | Validation, analysis, and report-generation utilities |

## Milestones

### Milestone 1: framework

- [x] Freeze provenance for the historical study.
- [x] Finalize initial rubric and annotation guide.
- [x] Define structured schemas for tasks, runs, annotations, and decisions.

### Milestone 2: benchmark and evidence

- [x] Create approximately 12 adversarial benchmark items.
- [x] Add one grounded scientific-document evaluation.
- [x] Build a contamination-resistant runner manifest.

### Milestone 3: evaluation

- [ ] Generate candidate runs in isolated conditions.
- [ ] Complete the single-human review and delayed self-repeat sample.
- [ ] Run at least two LLM judges.
- [ ] Calculate human-to-judge agreement and judge sensitivity.

Supporting machinery for this milestone is now implemented:

- blinded annotation manifest template;
- versioned LLM-judge prompt;
- JSON Schema-validated annotation input;
- exact/within-one agreement, weighted kappa, score correlations, MAE, RMSE, and
  critical-error comparison;
- synthetic dry-run records that are explicitly excluded from evaluation data.

### Milestone 4: portfolio report

- [ ] Create at least two MERCI-style decision records.
- [ ] Generate a concise Markdown report and PDF.
- [ ] Verify reproduction from a clean environment.
- [ ] Document limitations and recommended follow-up work.

## Status

The 12-item public development benchmark, fixture manifests, grounded-evaluation bundle,
rubric, schemas, and provenance freeze are implemented. No candidate model has yet been
run, and no evaluation result has been carried into this folder from the historical
comparison.

## Reproduce the framework checks

From the repository root:

```text
python -m pip install -r llm-evaluation-portfolio/requirements.txt
python llm-evaluation-portfolio/scripts/build_benchmark.py
python -m pytest llm-evaluation-portfolio/tests -q
```

