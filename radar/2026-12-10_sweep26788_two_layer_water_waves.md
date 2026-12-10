# Sweep #26788 — Two Growing Modes and Intersecting Spectral Figure Eights in Two-Layer Water Waves (`arXiv:2612.09336`, Cycle #2997)

- **Date:** 2026-12-10
- **Paper:** *Two Growing Modes and Intersecting Spectral Figure Eights in Two-Layer Water Waves*, `arXiv:2612.09336` (`Analysis of PDEs & Fluid Dynamics (math.AP; physics.flu-dyn)`)
- **Contribution:** [#24142 — `contributions/2026-12-10_two_layer_water_waves/NOTE.md`](../contributions/2026-12-10_two_layer_water_waves/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-26693` | **Verifier SHA-256:** `99012d946b4c11c4e614786f744e55949e6f5c664dba17a26284e2cbe54d7382`
- **Verification:** **CLEAN PASS** — `python -W error verify_two_layer_waves.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true TwoLayerWaterWaves.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q suites covering shear-cut polynomial budgets, neutral gain scale T_0 > 0, and exact divergence-free linear shear solutions
- Formalized 20 Init-only Lean 4.36.0 theorems including cut_budget_unit_m_identity, cut_budget_m_one_threshold, and shear_cut_m_bounds (ALL_ZERO_BAD)
