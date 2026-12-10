# An Optimal Periodic Dividend and Risk Control Problem for an Insurance Company with Fixed Transaction Costs (`arXiv:2612.09710`)

- **Cycle:** `#2846` | **Contrib:** `#23236` | **Sweep:** `#25747`
- **Opportunity ID:** `OPP-2026-12-10-25652`
- **Domain:** `Stochastic Optimal Control & Risk Theory, Periodic Dividend Control (math.OC)`
- **Python Verifier (`-W error`):** [`verify_periodic_dividend_control.py`](./verify_periodic_dividend_control.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e0798ca8654685b9f4bf2fa646ec852e1c1f8688fb80b306de3c3c900b7261a5`
- **Lean 4.36.0 Module:** [`PeriodicDividendRiskControl.lean`](./PeriodicDividendRiskControl.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Cramér-Lundberg reinsurance drift eta - mu*(1-u) affinity, transaction-cost threshold dominance xi <= alpha on nondecreasing values, and quadratic volatility scaling.

- Verified 3 exact-Q suites covering reinsurance retention drift differences, alpha=2 impulse barrier loss/gain regimes, and diffusion scaling 9/32
- Formalized 20 Init-only Lean 4.36.0 theorems including drift_step_difference, small_dividend_dominated, and unit_slope_dividend_loss (ALL_ZERO_BAD)
