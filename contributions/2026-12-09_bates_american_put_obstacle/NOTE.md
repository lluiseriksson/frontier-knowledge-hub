# A High-Order Compact ADI--IMEX Penalty Method for American Put Option Pricing under the Bates Stochastic Volatility Jump-Diffusion Model (`arXiv:2612.10106`)

- **Cycle:** `#2695` | **Contrib:** `#22300` | **Sweep:** `#24706`
- **Opportunity ID:** `OPP-2026-12-09-24611`
- **Domain:** `Quantitative Finance, American Option Pricing & Bates Jump-Diffusion (q-fin.PR)`
- **Python Verifier (`-W error`):** [`verify_bates_american_put_obstacle.py`](./verify_bates_american_put_obstacle.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=366ce4dff98a08fe192f7643a7857e7e3114d714822a9cbdf2c16bd973ab6344`
- **Lean 4.36.0 Module:** [`lean/BatesAmericanPutObstacle.lean`](./lean/BatesAmericanPutObstacle.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Bates American obstacle complementarity min(-LV, V - g) = 0, Feller bound 2*kappa*theta >= sigma^2, and jump-rate no-arbitrage bound.

- Verified 3 exact-Q LCP obstacle complementarity suites, Feller positivity margins, and jump-intensity rate constraints
- Formalized 20 Init-only Lean 4.36.0 theorems including lcp_min_zero_of_hold, feller_positivity_nonneg, and corr_cs_bound_sq (ALL_ZERO_BAD)
