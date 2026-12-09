# Sweep #22644 — Learning Emergent Many-Body Defect Interactions through Equivariant Graph Neural Networks (`arXiv:2612.10808`, Cycle #2412)

- **Date:** 2026-12-09
- **Paper:** *Learning Emergent Many-Body Defect Interactions through Equivariant Graph Neural Networks*, `arXiv:2612.10808` (`XY Nematic Topological Defects & Coarsening Dynamics (cond-mat.soft)`)
- **Contribution:** [#20538 — `contributions/2026-12-09_model_a_yurke_defect_energy/NOTE.md`](../contributions/2026-12-09_model_a_yurke_defect_energy/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22234` | **Verifier SHA-256:** `7bcbc8228a8b3ec42ec96f35090299d904ec5cfdc6c65b4e621ee747a6def460`
- **Verification:** **CLEAN PASS** — `python -W error verify_model_a_yurke_defect_energy.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ModelAYurkeDefectEnergy.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q stereographic XY energy positivity, Yurke defect decay negativity, and Landau restoring force sign checks
- Formalized 20 Init-only Lean 4.36.0 theorems including edgeCoupling_le_2kappa, totalEnergy2_le_4kappa, and polarRestoring_pos_below (ALL_ZERO_BAD)
