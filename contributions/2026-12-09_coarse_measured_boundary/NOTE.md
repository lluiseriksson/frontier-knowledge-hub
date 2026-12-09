# Boundary criterion in measured coarse geometry (`arXiv:2612.10451`)

- **Cycle:** `#2570` | **Contrib:** `#21460` | **Sweep:** `#23691`
- **Opportunity ID:** `OPP-2026-12-09-23596`
- **Domain:** `Metric Geometry, Coarse Amenability & Isoperimetric Boundaries (math.MG)`
- **Python Verifier (`-W error`):** [`verify_coarse_measured_boundary.py`](./verify_coarse_measured_boundary.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=4102b0dbe4141f2f52fb687961863ece53934ec411f7a21a6b31c861c05e434f`
- **Lean 4.36.0 Module:** [`lean/CoarseMeasuredBoundary.lean`](./lean/CoarseMeasuredBoundary.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies simplicial boundary cancellation partial^2 = 0, coarse Harnack density ratio bounds, and geometric-mean product measure.

- Verified 3 exact-Q simplicial boundary d^2=0 cancellation, coarse Harnack ratio, and product measure checks
- Formalized 20 Init-only Lean 4.36.0 theorems including simplicial_dd_zero, harnack_slack_nonneg, and coarse_iso_gap_nonneg (ALL_ZERO_BAD)
