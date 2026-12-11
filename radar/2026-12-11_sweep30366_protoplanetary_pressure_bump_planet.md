# Sweep #30366 — How Pressure Bump Morphology Dictates Planet Formation Efficiency in Protoplanetary Disks (`arXiv:2612.17332`, Cycle #3460)

- **Date:** 2026-12-11
- **Paper:** *How Pressure Bump Morphology Dictates Planet Formation Efficiency in Protoplanetary Disks*, `arXiv:2612.17332` (`Earth and Planetary Astrophysics (astro-ph.EP)`)
- **Contribution:** [#27215 — `contributions/2026-12-11_protoplanetary_pressure_bump_planet/NOTE.md`](../contributions/2026-12-11_protoplanetary_pressure_bump_planet/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30271` | **Verifier SHA-256:** `f7189cbacffb25d1d620a2e1eddc6a1efc82be67c56ea8a8d08b277ecc2fc931`
- **Verification:** **CLEAN PASS** — `python -W error verify_protoplanetary_pressure_bump_planet.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ProtoplanetaryPressureBumpPlanet.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q protoplanetary-disk suites confirming gap-center pressure slope, dust confinement fraction, and 7x7 (A, w) formation rate contrasts
- Formalized 20 Init-only Lean 4.36.0 theorems including gap_center_gradient_vanishes, dust_scale_height_ratio_lt_one, and stfrag_velocity_square_scaling (ALL_ZERO_BAD)
