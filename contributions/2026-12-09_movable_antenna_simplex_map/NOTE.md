# A Unified Framework for Efficient Movable Antenna Position Optimization (`arXiv:2612.10439`)

- **Cycle:** `#2574` | **Contrib:** `#21464` | **Sweep:** `#23695`
- **Opportunity ID:** `OPP-2026-12-09-23600`
- **Domain:** `Signal Processing, Movable Antenna Arrays & Ordered Simplex Bijection (eess.SP, cs.IT)`
- **Python Verifier (`-W error`):** [`verify_movable_antenna_simplex_map.py`](./verify_movable_antenna_simplex_map.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9c2469d411af1ea752813845a8f47bfbef1e5602ca1f20ac1084332a86259418`
- **Lean 4.36.0 Module:** [`lean/MovableAntennaSimplexMap.lean`](./lean/MovableAntennaSimplexMap.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies cumulative spacing simplex bijection y_i = x_i - s_i mapping min-gap constraints to 0<=y_1<=...<=y_N<=W_b and span telescoping.

- Verified 3 exact-Q simplex bijection preservation, antenna spacing telescoping, and unit-path modulus envelope checks
- Formalized 20 Init-only Lean 4.36.0 theorems including telescope_three_antennas, spacing_to_ordered_slack, and upper_aperture_feasible (ALL_ZERO_BAD)
