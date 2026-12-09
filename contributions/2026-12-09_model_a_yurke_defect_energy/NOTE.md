# Learning Emergent Many-Body Defect Interactions through Equivariant Graph Neural Networks (`arXiv:2612.10808`)

- **Cycle:** `#2412` | **Contrib:** `#20538` | **Sweep:** `#22644`
- **Opportunity ID:** `OPP-2026-12-09-22234`
- **Domain:** `XY Nematic Topological Defects & Coarsening Dynamics (cond-mat.soft)`
- **Python Verifier (`-W error`):** [`verify_model_a_yurke_defect_energy.py`](./verify_model_a_yurke_defect_energy.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=7bcbc8228a8b3ec42ec96f35090299d904ec5cfdc6c65b4e621ee747a6def460`
- **Lean 4.36.0 Module:** [`lean/ModelAYurkeDefectEnergy.lean`](./lean/ModelAYurkeDefectEnergy.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Model-A nematic coupling energy 0 <= kappa*(1 - cos) <= 2*kappa, Yurke annihilation sign, and Landau alignment attractor.

- Verified 3 exact-Q stereographic XY energy positivity, Yurke defect decay negativity, and Landau restoring force sign checks
- Formalized 20 Init-only Lean 4.36.0 theorems including edgeCoupling_le_2kappa, totalEnergy2_le_4kappa, and polarRestoring_pos_below (ALL_ZERO_BAD)
