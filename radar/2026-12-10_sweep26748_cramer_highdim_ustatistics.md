# Sweep #26748 — Cramer-type moderate deviations for high-dimensional U-statistics (`arXiv:2612.09435`, Cycle #2957)

- **Date:** 2026-12-10
- **Paper:** *Cramer-type moderate deviations for high-dimensional U-statistics*, `arXiv:2612.09435` (`Mathematical Statistics & Probability (stat.ME)`)
- **Contribution:** [#24102 — `contributions/2026-12-10_cramer_highdim_ustatistics/NOTE.md`](../contributions/2026-12-10_cramer_highdim_ustatistics/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26653` | **Verifier SHA-256:** `e0b13fc16d96393b98c3b0aafee1bb38d51d78db8cdda8b15640aa3f5eb22925`
- **Verification:** **CLEAN PASS** — `python -W error verify_cramer_ustatistics.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true CramerHighDimUStatistics.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering L_n^2 <= n self-normalized upper bounds, Lyapunov/correlation parameters a_r and kappa_{rho_0}, and pair U-statistic moments
- Formalized 20 Init-only Lean 4.36.0 theorems including self_norm_bound_2, self_norm_bound_3, and ar_le_one_sixth (ALL_ZERO_BAD)
