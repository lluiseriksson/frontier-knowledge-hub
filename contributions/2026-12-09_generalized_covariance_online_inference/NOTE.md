# Generalized Covariance Online Estimator and Sample Split Inference (`arXiv:2612.10038`)

- **Cycle:** `#2721` | **Contrib:** `#22741` | **Sweep:** `#25177`
- **Opportunity ID:** `OPP-2026-12-09-25082`
- **Domain:** `Econometrics & Statistics, Generalized Covariance & Sample Splitting (econ.EM, stat.AP)`
- **Python Verifier (`-W error`):** [`verify_gcov_online_inference.py`](./verify_gcov_online_inference.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ad1394590d6ac186510810c424935a69ce27151e137308dc77b962679e7c30ff`
- **Lean 4.36.0 Module:** [`lean/GeneralizedCovarianceOnlineInference.lean`](./lean/GeneralizedCovarianceOnlineInference.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies generalized covariance R^2(h) in [0,1], orthogonal zero-autocovariance vanishing, and 1/K sample-split variance scaling.

- Verified 3 exact-Q suites covering 9 generalized covariance horizon losses, exact zero R^2 white-noise sequence, and 4 K-fold split variances
- Formalized 20 Init-only Lean 4.36.0 theorems including r2_cs_bound_of_abs, r2_zero_iff_lag_zero, and sample_split_k_fold_strict (ALL_ZERO_BAD)
