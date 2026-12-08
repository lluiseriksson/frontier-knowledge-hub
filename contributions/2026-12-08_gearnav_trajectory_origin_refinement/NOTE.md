# GEAR-Nav: Geometric Energy-Guided Aggregation and Refinement for Vision-Language Navigation (`arXiv:2612.11564`)

- **Cycle:** `#2054` | **Contrib:** `#18565` | **Sweep:** `#20061`
- **Opportunity ID:** `OPP-2026-12-08-20091`
- **Domain:** `Vision-Language Navigation & Flow Trajectories (cs.RO)`
- **Python Verifier (`-W error`):** [`verify_gearnav_trajectory_origin_refinement.py`](./verify_gearnav_trajectory_origin_refinement.py) — `CHECKS=7`, `OVERALL: ALL PASS`, `CERT_SHA256=8c9d5635fa1279bac95eebeef9e7e1284b62a1e839cfba6d01cee8a86099ba0b`
- **Lean 4.36.0 Module:** [`lean/GearnavTrajectoryOriginRefinement.lean`](./lean/GearnavTrajectoryOriginRefinement.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies origin-anchored 2D flow trajectories p_0=(0,0), path displacement telescoping, and Cauchy-Schwarz path-length bound ||p_{H-1}||^2 <= (H-1) sum ||dp_t||^2.

- Verified 7 exact-Q origin-anchored flow interpolations, waypoint velocity invariances, and Cauchy-Schwarz path-length bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including flow_origin_preserved, path_telescope_3, and frobSq2_symm (ALL_ZERO_BAD)
