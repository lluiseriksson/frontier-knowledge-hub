# Sweep #28371 — Causilo 1.5 Technical Report (`arXiv:2612.08668`, Cycle #3245)

- **Date:** 2026-12-10
- **Paper:** *Causilo 1.5 Technical Report*, `arXiv:2612.08668` (`Machine Learning (cs.LG)`)
- **Contribution:** [#25500 — `contributions/2026-12-10_causilo_tabular_pinball/NOTE.md`](../contributions/2026-12-10_causilo_tabular_pinball/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28276` | **Verifier SHA-256:** `a045c5c0b8d300b12c35fa1288addba3311629f2bc28dbdc4d09d7a8bc371c66`
- **Verification:** **CLEAN PASS** — `python -W error verify_causilo_tabular_pinball.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CausiloTabularPinball.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q tabular foundation suites confirming 999-quantile pinball L1 equivalence, trimmed mean outlier robustness, and exact column permutation invariance
- Formalized 20 Init-only Lean 4.36.0 theorems including pinball_neg_branch_nonneg, robust_view_saturation_bound, and trimmed_sum_upper_bound (ALL_ZERO_BAD)
