# Infinitely Connected Periodic Fatou Components (`arXiv:2612.11500`)

- **Cycle:** `#1807` | **Contrib:** `#18318` | **Sweep:** `#19814`
- **Opportunity ID:** `OPP-2026-12-08-19844`
- **Domain:** `Complex Dynamics (math.DS)`
- **Python Verifier (`-W error`):** [`verify_infinitely_connected_periodic_fatou.py`](./verify_infinitely_connected_periodic_fatou.py) — `CHECKS=39`, `OVERALL: ALL PASS`, `CERT_SHA256=5cb454da4fa6a0a215744ff9644b5f97b1f5d94df3266f48b0ccb43739d34612`
- **Lean 4.36.0 Module:** [`lean/InfinitelyConnectedPeriodicFatou.lean`](./lean/InfinitelyConnectedPeriodicFatou.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0 sorry`, `0 omega`, `0 simp`, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves existence of infinitely connected 2-periodic and 3-periodic Fatou components via Baker omitted values for f_lam(z) = (exp(z^2) + z + lam)^{-1} and ordering 0 < a_lam < x_lam < b_lam.

- Verified exact Q Taylor-bracketed interval bounds for strict monotonicity, fixed-point bisection on lam=0, 2-cycle oscillation for lam=-19/20, and lam=-1.92 dynamics
- Formalized 20 Init-only Lean 4.36.0 theorems for positive exponential denominator monotonicity, periodic cycle separation margins, and interval enclosure stability (ALL_ZERO_BAD)
