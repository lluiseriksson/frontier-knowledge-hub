# The Price of Adaptivity for Trust Region Methods in Nonconvex Optimization (`arXiv:2612.08428`)

- **Cycle:** `#3317` | **Contrib:** `#25902` | **Sweep:** `#28888`
- **Opportunity ID:** `OPP-2026-12-10-28793`
- **Domain:** `Optimization and Control (math.OC)`
- **Python Verifier (`-W error`):** [`verify_adaptive_trust_region_price.py`](./verify_adaptive_trust_region_price.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ad87cb8da2aa1b67c2870bdfd6edaa434ffca25fa4e4792d50332b07db1344da`
- **Lean 4.36.0 Module:** [`AdaptiveTrustRegionPrice.lean`](./AdaptiveTrustRegionPrice.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies ratio-averaging pigeonhole lemma isolating scales i in {2, 3} satisfying S_N(sigma_i) <= (2N/m) sigma_i (lem:ratio-averaging), smooth gap bound D_f <= 117/50 (lem:construction-gap), and piecewise radius update [1, 2, 4].

- Verified 3 exact-Q nonconvex-optimization suites confirming ratio-averaging pigeonhole scales, smooth gap ceiling 117/50, and mandatory TR acceptance
- Formalized 20 Init-only Lean 4.36.0 theorems including pigeonhole_two_buckets, ratio_averaging_scaled, and dual_cutoff_symmetry (ALL_ZERO_BAD)
