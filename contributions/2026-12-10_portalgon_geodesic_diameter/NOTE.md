# Computing the geodesic diameter of portalgons (`arXiv:2612.09844`)

- **Cycle:** `#2814` | **Contrib:** `#23204` | **Sweep:** `#25715`
- **Opportunity ID:** `OPP-2026-12-10-25620`
- **Domain:** `Computational Geometry & Metric Surfaces, Geodesic Diameter of Portalgons (cs.CG)`
- **Python Verifier (`-W error`):** [`verify_portalgon_diameter.py`](./verify_portalgon_diameter.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=daaf28d2fc57e94b54e8d956cb4c73dc453509f00d9dc497c5fe28202fa7c05f`
- **Lean 4.36.0 Module:** [`lean/PortalgonDiameter.lean`](./lean/PortalgonDiameter.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies graded gate bounds (slack=243/64, rho=389/1024), telescoping area-charge (12, min_area=8), planar exponent gap (13/4), and surface grid size (114,688).

- Verified 3 exact-Q suites covering terminal/cut gate slacks, monotone area-charge telescoping, and (1-eps) geodesic diameter complexity bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including terminal_dist_sandwich, area_charge_nonneg_sq_step, and grid_complexity_pos (ALL_ZERO_BAD)
