# Sweep #24706 — A High-Order Compact ADI--IMEX Penalty Method for American Put Option Pricing under the Bates Stochastic Volatility Jump-Diffusion Model (`arXiv:2612.10106`, Cycle #2695)

- **Date:** 2026-12-09
- **Paper:** *A High-Order Compact ADI--IMEX Penalty Method for American Put Option Pricing under the Bates Stochastic Volatility Jump-Diffusion Model*, `arXiv:2612.10106` (`Quantitative Finance, American Option Pricing & Bates Jump-Diffusion (q-fin.PR)`)
- **Contribution:** [#22300 — `contributions/2026-12-09_bates_american_put_obstacle/NOTE.md`](../contributions/2026-12-09_bates_american_put_obstacle/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-24611` | **Verifier SHA-256:** `366ce4dff98a08fe192f7643a7857e7e3114d714822a9cbdf2c16bd973ab6344`
- **Verification:** **CLEAN PASS** — `python -W error verify_bates_american_put_obstacle.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true BatesAmericanPutObstacle.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q LCP obstacle complementarity suites, Feller positivity margins, and jump-intensity rate constraints
- Formalized 20 Init-only Lean 4.36.0 theorems including lcp_min_zero_of_hold, feller_positivity_nonneg, and corr_cs_bound_sq (ALL_ZERO_BAD)
