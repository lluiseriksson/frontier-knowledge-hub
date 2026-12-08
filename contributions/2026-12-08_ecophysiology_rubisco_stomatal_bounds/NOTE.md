# Global variation in ecosystem-scale stomatal and non-stomatal responses to soil drying (`arXiv:2612.11342`)

- **Cycle:** `#2178` | **Contrib:** `#18844` | **Sweep:** `#20630`
- **Opportunity ID:** `OPP-2026-12-08-20660`
- **Domain:** `Plant Ecophysiology & Stomatal Conductance Scaling (physics.geo-ph)`
- **Python Verifier (`-W error`):** [`verify_ecophysiology_rubisco_stomatal_bounds.py`](./verify_ecophysiology_rubisco_stomatal_bounds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2a0ccdea8218f281e003a3b264cb1bba286c631c4e678df49848361599a9bf44`
- **Lean 4.36.0 Module:** [`lean/EcophysiologyRubiscoStomatalBounds.lean`](./lean/EcophysiologyRubiscoStomatalBounds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Farquhar Rubisco assimilation compensation point and strict capacity upper bound A_n < V_cmax - R_d alongside LAI scaling.

- Verified 3 exact-Q Rubisco assimilation rates, Medlyn stomatal lower bounds g_s >= g_0, and LAI canopy scalings
- Formalized 20 Init-only Lean 4.36.0 theorems including grossNum_lt_cap, vcEco_add_lai, and grossNum_comp_point (ALL_ZERO_BAD)
