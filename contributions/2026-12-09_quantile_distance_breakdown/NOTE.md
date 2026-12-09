# Robust Aggregation in Arbitrary Spaces via Quantile Distance Minimization (`arXiv:2612.10318`)

- **Cycle:** `#2618` | **Contrib:** `#21853` | **Sweep:** `#24184`
- **Opportunity ID:** `OPP-2026-12-09-24089`
- **Domain:** `Machine Learning, Robust Metric Aggregation (cs.LG)`
- **Python Verifier (`-W error`):** [`verify_quantile_distance_breakdown.py`](./verify_quantile_distance_breakdown.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ecb7f010b84f29e39db8a78ee084c03406c56ea6d5533078d4b64d0710191dda`
- **Lean 4.36.0 Module:** [`lean/QuantileDistanceBreakdown.lean`](./lean/QuantileDistanceBreakdown.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies QDM_r finite-sample replacement breakdown eps* = ceil(min(r, 1-r)*n)/n symmetry, ceiling bracket min(r,1-r)<=eps*<min(r,1-r)+1/n, and triangle containment.

- Verified 3 exact-Q breakdown symmetry/envelope, corrupted metric triangle resilience, and 1D geometric median SOD optimality checks
- Formalized 20 Init-only Lean 4.36.0 theorems including sym_min_involution, ceil_div_lower, and ceil_div_upper (ALL_ZERO_BAD)
