# Analysis

This directory will contain scripts and generated metrics for:

- human-to-LLM-judge exact agreement;
- weighted kappa;
- score correlation;
- mean absolute score difference;
- criterion-level disagreement;
- position and verbosity sensitivity;
- judge bias;
- delayed self-repeat consistency.

Only direct, reproducible input tables are consumed. Generated metrics must be traceable
to immutable annotation files and a recorded analysis version.

Metric definitions and interpretation limits are in
[metrics-specification.md](metrics-specification.md). The first-pass LLM judge prompt is
in [judge-prompt.md](judge-prompt.md).

Synthetic files in `demo-annotations/` test the analysis script only; they are not
evaluation data.

Example:

```text
python analysis/agreement.py analysis/demo-annotations analysis/demo-output.json \
  --human human-demo --reviewers judge-a-demo
```

