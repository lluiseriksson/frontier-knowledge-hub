# Sweep #25216 — Recovering Accuracy from Completed Fine-Tuning Searches (`arXiv:2612.09948`, Cycle #2760)

- **Date:** 2026-12-09
- **Paper:** *Recovering Accuracy from Completed Fine-Tuning Searches*, `arXiv:2612.09948` (`Machine Learning, Fine-Tuning Calibration & Accuracy Recovery (cs.LG)`)
- **Contribution:** [#22780 — `contributions/2026-12-09_finetuning_accuracy_loss_decomposition/NOTE.md`](../contributions/2026-12-09_finetuning_accuracy_loss_decomposition/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25121` | **Verifier SHA-256:** `e3338ac92069439955990d02c79da40c38d360b550eb57aa570baaee909558f6`
- **Verification:** **CLEAN PASS** — `python -W error verify_finetuning_recovery.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FinetuningAccuracyRecovery.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 3 calibration-Bayes decompositions, error-calibration reversal (29/125 > 11/80), and native accuracy attribution (3/20)
- Formalized 20 Init-only Lean 4.36.0 theorems including lossDiff_eq_calib_minus_bayes, errorMixCost_monotone_u, and nativeGain_eq_search_plus_arch (ALL_ZERO_BAD)
