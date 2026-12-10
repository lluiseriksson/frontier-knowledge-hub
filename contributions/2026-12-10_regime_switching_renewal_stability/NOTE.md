# Almost sure and moment exponential stability of regime-switching diffusions with renewal-driven impulses (`arXiv:2612.09707`)

- **Cycle:** `#2847` | **Contrib:** `#23237` | **Sweep:** `#25748`
- **Opportunity ID:** `OPP-2026-12-10-25653`
- **Domain:** `Stochastic Processes & Hybrid Systems, Markov-Renewal Impulses (math.PR)`
- **Python Verifier (`-W error`):** [`verify_regime_switching_stability.py`](./verify_regime_switching_stability.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=27bc484f3799aaa113f1d8b8d0eff91279d3860cc2453a537f6c1a8ca8b4e0af`
- **Lean 4.36.0 Module:** [`RegimeSwitchingRenewalStability.lean`](./RegimeSwitchingRenewalStability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies volatility-induced Lyapunov exponent Lambda=-11/20 < 0 with unstable mode +1/8, exact 2x2 sampled invariant balance (2/5, 3/5), and moment-vs-sample gap p*b^2 >= 0.

- Verified 3 exact-Q suites covering regime-averaged Lyapunov exponents, Markov-renewal kernel sum conservation, and p-th moment Jensen gaps
- Formalized 20 Init-only Lean 4.36.0 theorems including moment_exceeds_sample_gap, volatility_stabilizes_drift, and stationary_detailed_balance_2x2 (ALL_ZERO_BAD)
