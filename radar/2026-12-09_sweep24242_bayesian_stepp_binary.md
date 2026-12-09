# Sweep #24242 — Subpopulation Treatment Effect Pattern Plot (STEPP): A Computationally Efficient Bayesian Approach for Binary Outcomes (`arXiv:2612.10146`, Cycle #2676)

- **Date:** 2026-12-09
- **Paper:** *Subpopulation Treatment Effect Pattern Plot (STEPP): A Computationally Efficient Bayesian Approach for Binary Outcomes*, `arXiv:2612.10146` (`Biostatistics Methodology, Bayesian STEPP Subpopulation Plots (stat.ME)`)
- **Contribution:** [#21911 — `contributions/2026-12-09_bayesian_stepp_binary/NOTE.md`](../contributions/2026-12-09_bayesian_stepp_binary/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24147` | **Verifier SHA-256:** `925d944f1267eebf546c21878f6da0a1a1cb0b1f3348e0b76e621f8cd783308e`
- **Verification:** **CLEAN PASS** — `python -W error verify_bayesian_stepp_binary.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BayesianSteppBinary.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q conjugate Beta posterior means (Jeffreys & Laplace priors), window overlap ratios 1 - 1/L, and convex treatment contrasts
- Formalized 20 Init-only Lean 4.36.0 theorems including beta_mean_bounded_zero_one, stepp_reconstruction_linearity, and centered_stat_shift_invariant (ALL_ZERO_BAD)
