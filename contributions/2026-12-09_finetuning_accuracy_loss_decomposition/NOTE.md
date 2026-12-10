# Recovering Accuracy from Completed Fine-Tuning Searches (`arXiv:2612.09948`)

- **Cycle:** `#2760` | **Contrib:** `#22780` | **Sweep:** `#25216`
- **Opportunity ID:** `OPP-2026-12-09-25121`
- **Domain:** `Machine Learning, Fine-Tuning Calibration & Accuracy Recovery (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_finetuning_recovery.py`](./verify_finetuning_recovery.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e3338ac92069439955990d02c79da40c38d360b550eb57aa570baaee909558f6`
- **Lean 4.36.0 Module:** [`lean/FinetuningAccuracyRecovery.lean`](./lean/FinetuningAccuracyRecovery.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies calibration-minus-Bayes loss decomposition, Brier error-calibration reversal (29/125 > 11/80), and search-vs-architecture recovery attribution.

- Verified 3 exact-Q suites covering 3 calibration-Bayes decompositions, error-calibration reversal (29/125 > 11/80), and native accuracy attribution (3/20)
- Formalized 20 Init-only Lean 4.36.0 theorems including lossDiff_eq_calib_minus_bayes, errorMixCost_monotone_u, and nativeGain_eq_search_plus_arch (ALL_ZERO_BAD)
