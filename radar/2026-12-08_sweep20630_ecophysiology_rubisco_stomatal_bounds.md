# Sweep #20630 — Global variation in ecosystem-scale stomatal and non-stomatal responses to soil drying (`arXiv:2612.11342`, Cycle #2178)

- **Date:** 2026-12-08
- **Paper:** *Global variation in ecosystem-scale stomatal and non-stomatal responses to soil drying*, `arXiv:2612.11342` (`Plant Ecophysiology & Stomatal Conductance Scaling (physics.geo-ph)`)
- **Contribution:** [#18844 — `contributions/2026-12-08_ecophysiology_rubisco_stomatal_bounds/NOTE.md`](../contributions/2026-12-08_ecophysiology_rubisco_stomatal_bounds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20660` | **Verifier SHA-256:** `2a0ccdea8218f281e003a3b264cb1bba286c631c4e678df49848361599a9bf44`
- **Verification:** **CLEAN PASS** — `python -W error verify_ecophysiology_rubisco_stomatal_bounds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EcophysiologyRubiscoStomatalBounds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Rubisco assimilation rates, Medlyn stomatal lower bounds g_s >= g_0, and LAI canopy scalings
- Formalized 20 Init-only Lean 4.36.0 theorems including grossNum_lt_cap, vcEco_add_lai, and grossNum_comp_point (ALL_ZERO_BAD)
