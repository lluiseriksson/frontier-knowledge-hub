# Sweep #26255 — When Does Task Alignment Survive Distribution Shift? A Controlled Low-Rank Feature Synthesis Benchmark (`arXiv:2612.09556`, Cycle #2909)

- **Date:** 2026-12-10
- **Paper:** *When Does Task Alignment Survive Distribution Shift? A Controlled Low-Rank Feature Synthesis Benchmark*, `arXiv:2612.09556` (`Machine Learning & Distribution Shift (cs.LG)`)
- **Contribution:** [#23674 — `contributions/2026-12-10_task_alignment_shift/NOTE.md`](../contributions/2026-12-10_task_alignment_shift/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26160` | **Verifier SHA-256:** `35df338260d5c5ab65881c8d26eb7dec89c18f2efc8c902d4e3fe8f2c3821aa2`
- **Verification:** **CLEAN PASS** — `python -W error verify_task_alignment_shift.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TaskAlignmentShift.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q matrix suites covering the exact R_rho - R_{rho_0} shift identity, Schur-complement global optimum, and 1e-3 ridge normal equation solve
- Formalized 20 Init-only Lean 4.36.0 theorems including risk_shift_linear_in_rho, ridge_det_pos_margin, and schur_cov_pos_def (ALL_ZERO_BAD)
