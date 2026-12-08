# Sweep #20572 — Energy-growth constraints from gamma-ray burst afterglow images: robustness to density and brightness evolution (`arXiv:2612.11485`, Cycle #2120)

- **Date:** 2026-12-08
- **Paper:** *Energy-growth constraints from gamma-ray burst afterglow images: robustness to density and brightness evolution*, `arXiv:2612.11485` (`GRB Blast-Wave Energy Injection & Stratification (astro-ph.HE)`)
- **Contribution:** [#18786 — `contributions/2026-12-08_grb_afterglow_energy_growth/NOTE.md`](../contributions/2026-12-08_grb_afterglow_energy_growth/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-20602` | **Verifier SHA-256:** `e3e113a877b232214347d37c4622fb14d3270f7f019ee3fe4a72b20e0787a8ad`
- **Verification:** **CLEAN PASS** — `python -W error verify_grb_afterglow_energy_growth.py` -> `CHECKS=18`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GrbAfterglowEnergyGrowth.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 18 exact-Q stratification sweeps k in [0, 2] confirming e >= 2r - 1 = 4h - 3 and image aspect floors
- Formalized 20 Init-only Lean 4.36.0 theorems including eGrowth_ge_wind, wind_eq_hFloor_cleared, and aspectMax2_mono (ALL_ZERO_BAD)
