# Provenance

This directory records where portfolio material came from and which historical artifacts
may influence a model's behavior.

## Source repository

- Repository: `ssiccardi/rabi_exercise`
- Historical report: `../../model_comparison.md`
- Historical PDF: `../../model_comparison.pdf`
- Primary source folders: `../../haiku45`, `../../haiku45b`, `../../opus55`,
  `../../paper1projecthaiku`, and `../../paper1projectopus`

## Provenance classes

| Class | Meaning | Intended use |
|---|---|---|
| `legacy` | Historical experiment material | Audit trail and rubric calibration |
| `derived-public` | New tasks adapted from visible legacy material | Development set only |
| `private-holdout` | Unpublished task material | Final contamination check |
| `generated` | Rebuilt benchmark or report output | Reproducible artifact |
| `reviewed` | Human-annotated material | Evaluation reference |

## Known contamination risks

- The original comparison is public in the source repository.
- Prompt 3's Haiku file appears to reuse the Opus answer.
- Prompt 2's Haiku implementation may also have reused workspace context.
- The original models had access to shared files.
- Follow-up requests were not distributed equally across models.
- Human edits exist in some delivered solutions.

These facts do not invalidate the historical work. They limit what can be inferred from
it as a benchmark. They will be disclosed in all portfolio reports.

## Pending provenance records

- Source commit and file hashes.
- Imported-file list.
- Public/private status for every benchmark item.
- Model configuration and tool access for every run.
- Human intervention log.

