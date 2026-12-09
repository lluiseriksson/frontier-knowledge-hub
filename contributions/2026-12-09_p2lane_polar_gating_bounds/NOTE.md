# P2Lane: Perspective-Guided Adaptive Polar Modeling for Monocular 3D Lane Detection (`arXiv:2612.10750`)

- **Cycle:** `#2444` | **Contrib:** `#20570` | **Sweep:** `#22676`
- **Opportunity ID:** `OPP-2026-12-09-22266`
- **Domain:** `Perspective-Guided Polar Feature Gating (cs.CV)`
- **Python Verifier (`-W error`):** [`verify_p2lane_polar_gating_bounds.py`](./verify_p2lane_polar_gating_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=536bba92ed476c1e62c8f8bbb2aefea62c97d3bbb80d983a4d049b206ce268ba`
- **Lean 4.36.0 Module:** [`lean/P2LanePolarGatingBounds.lean`](./lean/P2LanePolarGatingBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies convex feature gating weight (1 - gamma) + gamma * g in [1 - gamma, 1] subset [0, 1] and polar squared-norm symmetries.

- Verified 3 exact-Q convex lower gating modulation, polar Euclidean symmetry, and inverse-depth attenuation checks
- Formalized 20 Init-only Lean 4.36.0 theorems including gate_weight_le_top, gate_weight_monotone_gamma, and polar_sq_scale (ALL_ZERO_BAD)
