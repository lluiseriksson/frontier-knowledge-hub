# Sweep #28384 — What-If Weights: Adapting a Frozen World Model to Physical Faults with a Few Dials (`arXiv:2612.08607`, Cycle #3258)

- **Date:** 2026-12-10
- **Paper:** *What-If Weights: Adapting a Frozen World Model to Physical Faults with a Few Dials*, `arXiv:2612.08607` (`Robotics / Vision / ML (cs.RO; cs.CV; cs.LG)`)
- **Contribution:** [#25513 — `contributions/2026-12-10_whatif_weights_dials/NOTE.md`](../contributions/2026-12-10_whatif_weights_dials/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28289` | **Verifier SHA-256:** `2032c5b203724d25b78903b591308c895881c2be293e22b76e88dcc9ab7f39b8`
- **Verification:** **CLEAN PASS** — `python -W error verify_whatif_weights_dials.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true WhatifWeightsDials.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q physical fault adaptation suites confirming affine dial blending, SPD precision det=23 MAP inversion c*=[19/23, 47/23], and quadratic excess 29/18
- Formalized 20 Init-only Lean 4.36.0 theorems including prior_plus_data_spd_diag, map_objective_quadratic_excess, and precision_determinant_positive (ALL_ZERO_BAD)
