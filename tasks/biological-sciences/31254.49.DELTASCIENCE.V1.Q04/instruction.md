# Review reciprocal methylation effects without inventing coverage

A proposed follow-up list calls regions “reciprocally changed by Tet1 isoform manipulation” whenever the mean Tet1L-minus-Tet1S effect exceeds 10 percentage points in opposite directions for VP64 and SID4X. Review whether that list is stable to the available biological repeats and whether its strongest candidates support a general autosomal interpretation. Use the real percentage matrix and assay metadata supplied here. This is a descriptive replication screen, not a reproduction of the study's count-based DMR test.

## Evidence and decisions

Identify all sample columns using their manipulation, isoform and replicate tokens, and reconcile them with the GEO titles and characteristics. GEO titles may write `TIL`/`TIS` where matrix columns write `T1L`/`T1S`; map by the recorded isoform and manipulation. Replicate suffixes within different groups do not define pairing. A matrix row is a published 25-CpG window; preserve its Probe, chromosome, boundaries and zero-based source row index. Skip blank physical lines when numbering data rows.

The estimand for each manipulation is the unpaired Tet1L-minus-Tet1S difference. Calculate the mean difference and the envelope of all four cross-replicate differences when all two L and two S percentages are finite. The envelope lower bound is `min(L)-max(S)` and upper bound is `max(L)-min(S)`. The repeat-consistent decision is increase when the lower bound is strictly greater than 10; decrease when the upper bound is strictly less than -10; unresolved otherwise. An incomplete manipulation is `not_evaluable`, not an imputed zero. Percentages are on the 0–100 scale. This fixed envelope defines the scoring target; it does not constitute a confidence interval or FDR procedure.

For VP64 and SID4X, distinguish the original mean-only reciprocal screen from the repeat-consistent reciprocal screen. A region passes either screen only if both manipulations have complete repeats. Report both hit counts, their overlap, and a chromosome breakdown. Analyze NFD similarly as a descriptive control; do not assume it removes all confounding or claim a significant interaction from separate direction labels.

Produce the entire repeat-consistent reciprocal list, ranked by descending `min(abs(VP64_lower),abs(VP64_upper),abs(SID4X_lower),abs(SID4X_upper))`, then source row index. Also produce its autosomal subset, using mouse chromosomes 1–19, with the same ranking. Do not discard X/Y from the primary analysis silently. Explain what the chromosome composition and absence of coverage and sex information allow you to conclude. A sex-chromosome hit is not automatically false and its presence is not evidence for an isoform-specific causal mechanism.

## Deliverables and scoring

Write `answer.json`, `reciprocal_regions.tsv`, `autosomal_regions.tsv`, an executable analysis and `review.md`, following `answer_schema.json`. All counts, source keys, complete-repeat decisions and selected/ranked region IDs must be exact. Numeric percentages and envelope values use absolute tolerance 1e-5 percentage points; comparisons use unrounded values. Include all reciprocal regions, including zero if none; do not manufacture a fixed-sized list.

Scoring covers sample/scale/missingness audit (0.20), full envelope eligibility and the two screen counts (0.30), candidate coordinates/ranking and chromosome sensitivity (0.30), and evidence limits demonstrated by the analysis (0.20). Scoring will not reward a count-based p value computed from reconstructed coverage, a proportion-scale threshold, or file presence. You may use any numerically equivalent implementation; no specific methylation package is required.


## Runtime layout

Public files: `/workspace/public/` (working directory). Keep scientific contracts unchanged. Complete submission: `/workspace/output/`. All required scientific data are provided locally.

Install analysis tools yourself; see `/workspace/SETUP.md`. Include installation commands, exact versions and failures in your trajectory. Software installation may use the network; scientific inputs remain the frozen local files.

## Complete submission gate

A full completion reward requires the scientifically correct outputs, nonempty `review.md`, and content-bearing analysis source. Source may be a top-level Python/R/shell/Julia/JavaScript/C/C++/Rust/MATLAB file. For another language or nested path, supply `analysis_manifest.json` with `{"analysis_path":"relative/path/to/source"}`. All files must be regular files inside the submission. This gate checks artifact structure; it does not execute arbitrary submitted code or certify narrative scientific claims. Program-science results and completion checks are reported separately; manual trajectory review remains required.
