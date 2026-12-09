# Sweep #23698 — A Mahalanobis Margin Bound on Task Confusion in Pretrained Class-Incremental Learning: From Infeasibility to Exponential Attenuation (`arXiv:2612.10430`, Cycle #2577)

- **Date:** 2026-12-09
- **Paper:** *A Mahalanobis Margin Bound on Task Confusion in Pretrained Class-Incremental Learning: From Infeasibility to Exponential Attenuation*, `arXiv:2612.10430` (`Continual Representation Learning & Mahalanobis Task-Confusion Bounds (cs.LG)`)
- **Contribution:** [#21467 — `contributions/2026-12-09_mahalanobis_task_confusion/NOTE.md`](../contributions/2026-12-09_mahalanobis_task_confusion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23603` | **Verifier SHA-256:** `a5b6d32643523eb5914296d5e2726534e33d6a46e5e6de2a808a4e09854d6638`
- **Verification:** **CLEAN PASS** — `python -W error verify_mahalanobis_task_confusion.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MahalanobisTaskConfusion.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q pooled covariance Mahalanobis symmetry, T(T-1) task confusion prefactor, and condition number bound checks
- Formalized 20 Init-only Lean 4.36.0 theorems including pooled_mahalanobis_symm, tc_prefactor_nonneg, and single_task_zero_confusion (ALL_ZERO_BAD)
