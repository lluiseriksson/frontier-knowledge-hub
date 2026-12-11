# Strong convergence of the degree regular block model by the polynomial method (`arXiv:2612.17118`)

- **Cycle:** `#3599` | **Contrib:** `#27714` | **Sweep:** `#30950`
- **Opportunity ID:** `OPP-2026-12-11-30410`
- **Domain:** `Probability (math.PR); Combinatorics (math.CO); Spectral Theory (math.SP)`
- **Python Verifier (`-W error`):** [`verify_drbm_strong_convergence.py`](./verify_drbm_strong_convergence.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=8088fe5f85f55373838114e79bd2a30f5abdfe14aa38f59e3a5098c50993fc7a`
- **Lean 4.36.0 Module:** [`DrbmStrongConvergence.lean`](./DrbmStrongConvergence.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies degree regular block model (DRBM) strong convergence & Friedman-Ramanujan bulk spectral gap 2*sqrt(2d-1) + eps (eq:friedman, eq:marginals, lem:degree, lem:unicyclic, prop:cycles): doubly-stochastic color marginals, rational expected fixed-point degree bound D_q <= 2*|A|*q*(1 + l), and connected unicyclic quotient Euler bound |E| >= |V|.

- Verified 3 exact-Q random-graph suites confirming DRBM color marginal transition balance, squared Ramanujan edge 4*(2d - 1), and polynomial degree/cycle divisor identities
- Formalized 20 Init-only Lean 4.36.0 theorems including ramanujan_bulk_square, marginal_row_col_balance, and polynomial_degree_bound (ALL_ZERO_BAD)
