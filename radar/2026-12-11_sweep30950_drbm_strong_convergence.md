# Sweep #30950 — Strong convergence of the degree regular block model by the polynomial method (`arXiv:2612.17118`, Cycle #3599)

- **Date:** 2026-12-11
- **Paper:** *Strong convergence of the degree regular block model by the polynomial method*, `arXiv:2612.17118` (`Probability (math.PR); Combinatorics (math.CO); Spectral Theory (math.SP)`)
- **Contribution:** [#27714 — `contributions/2026-12-11_drbm_strong_convergence/NOTE.md`](../contributions/2026-12-11_drbm_strong_convergence/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30410` | **Verifier SHA-256:** `8088fe5f85f55373838114e79bd2a30f5abdfe14aa38f59e3a5098c50993fc7a`
- **Verification:** **CLEAN PASS** — `python -W error verify_drbm_strong_convergence.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DrbmStrongConvergence.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q random-graph suites confirming DRBM color marginal transition balance, squared Ramanujan edge 4*(2d - 1), and polynomial degree/cycle divisor identities
- Formalized 20 Init-only Lean 4.36.0 theorems including ramanujan_bulk_square, marginal_row_col_balance, and polynomial_degree_bound (ALL_ZERO_BAD)
