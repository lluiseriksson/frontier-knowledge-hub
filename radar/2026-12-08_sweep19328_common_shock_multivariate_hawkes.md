# Sweep #19328 — Common Shock Multivariate Hawkes Processes and Multiscale Statistical Calibration (`arXiv:2612.11615`, Cycle #1766)

- **Date:** 2026-12-08
- **Paper:** *Common Shock Multivariate Hawkes Processes and Multiscale Statistical Calibration*, `arXiv:2612.11615` (`Point Processes & Mathematical Finance (math.PR, q-fin.ST)`)
- **Contribution:** [#17937 — `contributions/2026-12-08_common_shock_multivariate_hawkes/NOTE.md`](../contributions/2026-12-08_common_shock_multivariate_hawkes/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19358` | **Verifier SHA-256:** `fb0a717f504062568bdfeffaf063513199b96d27c5f0f3952d25766d73e51f78`
- **Verification:** **CLEAN PASS** — `python -W error verify_common_shock_multivariate_hawkes.py` -> `CHECKS=9`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CommonShockMultivariateHawkes.lean` -> `20` theorems, `0 sorry`, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified exact 2x2 Leontief branching matrix inverses (I-K)^{-1} >= I, diagonal self-excitation decoupling, and monotone Epps triangular integrals across sampling scales
- Formalized 20 Init-only Lean 4.36.0 theorems for Leontief determinant positivity, Epps boundary matching, scale monotonicity, and variance decomposition (ALL_ZERO_BAD)
