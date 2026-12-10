# Sweep #26217 — Explicit Strongly Polynomial Bounds for Mean-Payoff and Parity Games (`arXiv:2612.09645`, Cycle #2871)

- **Date:** 2026-12-10
- **Paper:** *Explicit Strongly Polynomial Bounds for Mean-Payoff and Parity Games*, `arXiv:2612.09645` (`Computational Complexity & Game Theory, Mean-Payoff & Parity Games (cs.CC)`)
- **Contribution:** [#23636 — `contributions/2026-12-10_strongly_poly_parity_games/NOTE.md`](../contributions/2026-12-10_strongly_poly_parity_games/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26122` | **Verifier SHA-256:** `1307ecbf750a42a692bc6ae91e5fcd388da96e97d01521d1baef2e73a10a3227`
- **Verification:** **CLEAN PASS** — `python -W error verify_strongly_poly_parity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true StronglyPolyParityGames.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering rank-1 ellipsoid matrix determinant law, eq:finite-step potential update, and strongly polynomial exponents 159 < 163 < 175 < 183
- Formalized 20 Init-only Lean 4.36.0 theorems including ellipsoid_factor_diff_squares, multiplicity_exact_within_window, and discount_recovery_denom_pos (ALL_ZERO_BAD)
