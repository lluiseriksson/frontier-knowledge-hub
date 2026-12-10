# Explicit Strongly Polynomial Bounds for Mean-Payoff and Parity Games (`arXiv:2612.09645`)

- **Cycle:** `#2871` | **Contrib:** `#23636` | **Sweep:** `#26217`
- **Opportunity ID:** `OPP-2026-12-10-26122`
- **Domain:** `Computational Complexity & Game Theory, Mean-Payoff & Parity Games (cs.CC)`
- **Python Verifier (`-W error`):** [`verify_strongly_poly_parity.py`](./verify_strongly_poly_parity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1307ecbf750a42a692bc6ae91e5fcd388da96e97d01521d1baef2e73a10a3227`
- **Lean 4.36.0 Module:** [`StronglyPolyParityGames.lean`](./StronglyPolyParityGames.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact rank-1 ellipsoid covariance determinant shrinkage (16/27 for N=2, 729/1024 for N=3), finite-step potential update 7/20, and cutoff bounds.

- Verified 3 exact-Q suites covering rank-1 ellipsoid matrix determinant law, eq:finite-step potential update, and strongly polynomial exponents 159 < 163 < 175 < 183
- Formalized 20 Init-only Lean 4.36.0 theorems including ellipsoid_factor_diff_squares, multiplicity_exact_within_window, and discount_recovery_denom_pos (ALL_ZERO_BAD)
