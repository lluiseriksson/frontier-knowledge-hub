# Sweep #28324 — General conditions for traveling wave formation and morphology in cell populations with chemotaxis toward consumable resources (`arXiv:2612.08799`, Cycle #3198)

- **Date:** 2026-12-10
- **Paper:** *General conditions for traveling wave formation and morphology in cell populations with chemotaxis toward consumable resources*, `arXiv:2612.08799` (`Analysis of PDEs / Populations and Evolution (math.AP; q-bio.PE)`)
- **Contribution:** [#25453 — `contributions/2026-12-10_chemotaxis_traveling_waves/NOTE.md`](../contributions/2026-12-10_chemotaxis_traveling_waves/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28229` | **Verifier SHA-256:** `365d025a68bea63ac24bff2c9786d31a3650b06a763cba26eab20303fa4ab9bb`
- **Verification:** **CLEAN PASS** — `python -W error verify_chemotaxis_traveling_waves.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ChemotaxisTravelingWaves.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q PDE traveling-wave suites confirming asymptotic biomass-resource conservation, exact discrete flux telescoping, and positive transform U = 9/5
- Formalized 20 Init-only Lean 4.36.0 theorems including mass_balance_asymptotic_invariant, flux_telescoping_vanishes, and degenerate_diffusion_transform_pos (ALL_ZERO_BAD)
