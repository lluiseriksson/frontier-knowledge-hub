# Sweep #28296 — Statistical Limits and Adaptive Estimation of pass@N (`arXiv:2612.08876`, Cycle #3170)

- **Date:** 2026-12-10
- **Paper:** *Statistical Limits and Adaptive Estimation of pass@N*, `arXiv:2612.08876` (`Machine Learning (cs.LG)`)
- **Contribution:** [#25425 — `contributions/2026-12-10_pass_at_n_estimation/NOTE.md`](../contributions/2026-12-10_pass_at_n_estimation/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28201` | **Verifier SHA-256:** `64e0c5706755ad5ed093c7b273647294dbce0b58550bc872707e3ad80d858d38`
- **Verification:** **CLEAN PASS** — `python -W error verify_pass_at_n_estimation.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PassAtNEstimation.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q pass@N suites confirming Bernstein unbiased coefficients [1, 1/2, 1/6, 0, 0], Chebyshev equioscillation attainment gap 1/4, and law of total variance excess
- Formalized 20 Init-only Lean 4.36.0 theorems including chebyshev_error_scale_eight, failure_prob_complement, and unit_prob_in_interval (ALL_ZERO_BAD)
