# Two Growing Modes and Intersecting Spectral Figure Eights in Two-Layer Water Waves (`arXiv:2612.09336`)

- **Cycle:** `#2997` | **Contrib:** `#24142` | **Sweep:** `#26788`
- **Opportunity ID:** `OPP-2026-12-10-26693`
- **Domain:** `Analysis of PDEs & Fluid Dynamics (math.AP; physics.flu-dyn)`
- **Python Verifier (`-W error`):** [`verify_two_layer_waves.py`](./verify_two_layer_waves.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=99012d946b4c11c4e614786f744e55949e6f5c664dba17a26284e2cbe54d7382`
- **Lean 4.36.0 Module:** [`TwoLayerWaterWaves.lean`](./TwoLayerWaterWaves.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies shear-cut quadratic budget eq:cut-budget and exact boundary identity (1 - th^2) + (1 + th)^2 = 2*(1 + th), gain scale positivity T_0 = (9+6z)/(32L^2) th:gain, and 2D Euler incompressibility/vorticity balance eq:euler.

- Verified 3 exact-Q suites covering shear-cut polynomial budgets, neutral gain scale T_0 > 0, and exact divergence-free linear shear solutions
- Formalized 20 Init-only Lean 4.36.0 theorems including cut_budget_unit_m_identity, cut_budget_m_one_threshold, and shear_cut_m_bounds (ALL_ZERO_BAD)
