# Sweep #19851 — Model-Aware Rate-Distortion Benchmarks and Operating-Point Information Requirements for Task-Oriented Source Coding (`arXiv:2612.11365`, Cycle #1844)

- **Date:** 2026-12-08
- **Paper:** *Model-Aware Rate-Distortion Benchmarks and Operating-Point Information Requirements for Task-Oriented Source Coding*, `arXiv:2612.11365` (`Information Theory & Task-Oriented Coding (cs.IT)`)
- **Contribution:** [#18355 — `contributions/2026-12-08_model_aware_rate_distortion/NOTE.md`](../contributions/2026-12-08_model_aware_rate_distortion/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19881` | **Verifier SHA-256:** `675012a516682df951cd4e86ac52792c45d936116cc90eb901e45b11bb401a36`
- **Verification:** **CLEAN PASS** — `python -W error verify_model_aware_rate_distortion.py` -> `CHECKS=34`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ModelAwareRateDistortion.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact Q dyadic Gibbs operating points, unit marginal normalization, exact contrast ratios 2^{lambda(eta_k - eta_l)}, and Hamming distortion bounds
- Formalized 20 Init-only Lean 4.36.0 theorems for Gibbs weight monotonicity, transitive ratio exponents, and m-1 active contrast counts (ALL_ZERO_BAD)
