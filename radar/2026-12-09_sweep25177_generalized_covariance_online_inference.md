# Sweep #25177 — Generalized Covariance Online Estimator and Sample Split Inference (`arXiv:2612.10038`, Cycle #2721)

- **Date:** 2026-12-09
- **Paper:** *Generalized Covariance Online Estimator and Sample Split Inference*, `arXiv:2612.10038` (`Econometrics & Statistics, Generalized Covariance & Sample Splitting (econ.EM, stat.AP)`)
- **Contribution:** [#22741 — `contributions/2026-12-09_generalized_covariance_online_inference/NOTE.md`](../contributions/2026-12-09_generalized_covariance_online_inference/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25082` | **Verifier SHA-256:** `ad1394590d6ac186510810c424935a69ce27151e137308dc77b962679e7c30ff`
- **Verification:** **CLEAN PASS** — `python -W error verify_gcov_online_inference.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GeneralizedCovarianceOnlineInference.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering 9 generalized covariance horizon losses, exact zero R^2 white-noise sequence, and 4 K-fold split variances
- Formalized 20 Init-only Lean 4.36.0 theorems including r2_cs_bound_of_abs, r2_zero_iff_lag_zero, and sample_split_k_fold_strict (ALL_ZERO_BAD)
