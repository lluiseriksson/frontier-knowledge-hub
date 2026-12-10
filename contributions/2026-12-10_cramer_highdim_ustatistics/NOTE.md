# Cramer-type moderate deviations for high-dimensional U-statistics (`arXiv:2612.09435`)

- **Cycle:** `#2957` | **Contrib:** `#24102` | **Sweep:** `#26748`
- **Opportunity ID:** `OPP-2026-12-10-26653`
- **Domain:** `Mathematical Statistics & Probability (stat.ME)`
- **Python Verifier (`-W error`):** [`verify_cramer_ustatistics.py`](./verify_cramer_ustatistics.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e0b13fc16d96393b98c3b0aafee1bb38d51d78db8cdda8b15640aa3f5eb22925`
- **Lean 4.36.0 Module:** [`CramerHighDimUStatistics.lean`](./CramerHighDimUStatistics.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies self-normalized t-statistic Cauchy-Schwarz bound L_{n,j}^2 <= n via 2- and 3-term Lagrange square identities, Lyapunov exponent ratio a_r = 1/2 - 1/r = (r - 2)/(2r) for 2 < r <= 3, and symmetric kernel pair U-statistic mean preservation.

- Verified 3 exact-Q suites covering L_n^2 <= n self-normalized upper bounds, Lyapunov/correlation parameters a_r and kappa_{rho_0}, and pair U-statistic moments
- Formalized 20 Init-only Lean 4.36.0 theorems including self_norm_bound_2, self_norm_bound_3, and ar_le_one_sixth (ALL_ZERO_BAD)
