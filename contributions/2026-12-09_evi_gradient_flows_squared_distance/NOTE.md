# Splitting the squared distance: EVI gradient flows beyond one-sided curvature (`arXiv:2612.09936`)

- **Cycle:** `#2770` | **Contrib:** `#22790` | **Sweep:** `#25226`
- **Opportunity ID:** `OPP-2026-12-09-25131`
- **Domain:** `Optimal Transport & Metric Geometry, EVI Gradient Flows (math.MG, math.FA)`
- **Python Verifier (`-W error`):** [`verify_evi_gradient_flows.py`](./verify_evi_gradient_flows.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ed06c1d07204df856aba785e2b77f4e1c4f17b62fcca20729c3075cf310e4b5c`
- **Lean 4.36.0 Module:** [`lean/EVIGradientFlowsDistance.lean`](./lean/EVIGradientFlowsDistance.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies lambda-geodesic convexity (Q=81/16), proximal EVI arrival-credit balance (w=3/2), and Riccati-half mixed curvature proxy.

- Verified 3 exact-Q suites covering geodesic convexity equality (Q=81/16), proximal EVI credit w=3/2 across multiple targets, and mixed curvature parameter R=2
- Formalized 20 Init-only Lean 4.36.0 theorems including evi_distGap2_factor, evi_proximal_exact_identity, and quadInterp_midpoint_balance (ALL_ZERO_BAD)
