# Sweep #25715 — Computing the geodesic diameter of portalgons (`arXiv:2612.09844`, Cycle #2814)

- **Date:** 2026-12-10
- **Paper:** *Computing the geodesic diameter of portalgons*, `arXiv:2612.09844` (`Computational Geometry & Metric Surfaces, Geodesic Diameter of Portalgons (cs.CG)`)
- **Contribution:** [#23204 — `contributions/2026-12-10_portalgon_geodesic_diameter/NOTE.md`](../contributions/2026-12-10_portalgon_geodesic_diameter/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-25620` | **Verifier SHA-256:** `daaf28d2fc57e94b54e8d956cb4c73dc453509f00d9dc497c5fe28202fa7c05f`
- **Verification:** **CLEAN PASS** — `python -W error verify_portalgon_diameter.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PortalgonDiameter.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering terminal/cut gate slacks, monotone area-charge telescoping, and (1-eps) geodesic diameter complexity bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including terminal_dist_sandwich, area_charge_nonneg_sq_step, and grid_complexity_pos (ALL_ZERO_BAD)
