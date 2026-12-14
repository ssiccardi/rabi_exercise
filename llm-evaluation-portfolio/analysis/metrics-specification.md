# Agreement and Bias Metrics

## Purpose

These metrics compare:

1. the single human review with each LLM judge;
2. one LLM judge with another;
3. the human first pass with the delayed self-repeat pass.

The result is not called inter-reviewer agreement: only one human reviewer is currently
available.

## Inputs

All analyses consume annotations that validate against
`schemas/annotation.schema.json`. The evaluator keys records by `(benchmark_version,
task_id, run_id, reviewer_id, pass_number)`.

## Pre-processing

- Exclude `N/A` dimensions pairwise.
- Analyze the six rubric dimensions separately and as a normalized mean.
- Exclude non-overlapping annotation pairs.
- Preserve `pass_number`: never average a first and repeat pass silently.
- Report the number of matched records.

## Reported metrics

### Exact and tolerance agreement

- Exact agreement: fraction of identical integer scores.
- Within-one agreement: fraction with absolute difference at most 1.

### Weighted kappa

Quadratic weighted Cohen's kappa is reported for each criterion when at least two score
levels occur for both reviewers. It is omitted otherwise.

The interpretation is descriptive, not a quality certification:

| Kappa | Label |
|---:|---|
| < 0 | below chance |
| 0.00–0.20 | slight |
| 0.21–0.40 | fair |
| 0.41–0.60 | moderate |
| 0.61–0.80 | substantial |
| 0.81–1.00 | almost perfect |

Small sample sizes make these bands unstable.

### Continuous comparisons

For normalized task scores (0-100):

- Pearson correlation;
- Spearman rank correlation;
- mean absolute error;
- mean signed difference (`judge - human`);
- root mean squared difference.

Constant vectors do not have a defined correlation. Report `null`, not zero.

### Critical errors

For every run, report:

- human detected / judge detected;
- human detected / judge missed;
- human missed / judge detected;
- exact agreement on each `CE1`-`CE5` flag.

Detection recall is reported with the human as reference, but the reverse disagreement
rate is also shown because a human annotation may itself be incomplete.

## Bias and sensitivity

Where the sample permits, break results down by:

- rubric criterion;
- task weight;
- task family;
- candidate run length or output size;
- candidate order;
- judge prompt version;
- repeated judge run.

A position-bias check swaps candidate order and requires the judge to score each run
independently. Candidate names remain hidden.

## Limits

- One human reviewer cannot provide inter-reviewer agreement.
- A delayed repeat measures self-consistency, not independent agreement.
- LLM-judge agreement with a human is evidence of alignment, not validity.
- A high aggregate correlation can hide criterion-level or major-error disagreement.

