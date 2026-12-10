# Sweep #25226 — Splitting the squared distance: EVI gradient flows beyond one-sided curvature (`arXiv:2612.09936`, Cycle #2770)

- **Date:** 2026-12-09
- **Paper:** *Splitting the squared distance: EVI gradient flows beyond one-sided curvature*, `arXiv:2612.09936` (`Optimal Transport & Metric Geometry, EVI Gradient Flows (math.MG, math.FA)`)
- **Contribution:** [#22790 — `contributions/2026-12-09_evi_gradient_flows_squared_distance/NOTE.md`](../contributions/2026-12-09_evi_gradient_flows_squared_distance/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-25131` | **Verifier SHA-256:** `ed06c1d07204df856aba785e2b77f4e1c4f17b62fcca20729c3075cf310e4b5c`
- **Verification:** **CLEAN PASS** — `python -W error verify_evi_gradient_flows.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EVIGradientFlowsDistance.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering geodesic convexity equality (Q=81/16), proximal EVI credit w=3/2 across multiple targets, and mixed curvature parameter R=2
- Formalized 20 Init-only Lean 4.36.0 theorems including evi_distGap2_factor, evi_proximal_exact_identity, and quadInterp_midpoint_balance (ALL_ZERO_BAD)
