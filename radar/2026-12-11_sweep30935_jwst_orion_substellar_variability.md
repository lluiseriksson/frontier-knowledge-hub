# Sweep #30935 — Storms are Brewing in Orion: A First Look at Variability Results from a Sample of Young Substellar Worlds (`arXiv:2612.17150`, Cycle #3584)

- **Date:** 2026-12-11
- **Paper:** *Storms are Brewing in Orion: A First Look at Variability Results from a Sample of Young Substellar Worlds*, `arXiv:2612.17150` (`Earth and Planetary Astrophysics (astro-ph.EP); Solar and Stellar Astrophysics (astro-ph.SR)`)
- **Contribution:** [#27699 — `contributions/2026-12-11_jwst_orion_substellar_variability/NOTE.md`](../contributions/2026-12-11_jwst_orion_substellar_variability/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30395` | **Verifier SHA-256:** `d20aa232567bcd1585c1ea60337cfe5a01ae2ab3a41881fa3c6523a16ebce446`
- **Verification:** **CLEAN PASS** — `python -W error verify_jwst_orion_substellar_variability.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true JwstOrionSubstellarVariability.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q exoplanet/brown-dwarf suites confirming GO 8155 sample partitions (51 total, 29 var, 14 periodic), 25/16 band ratio, and Matern-3/2 decay
- Formalized 20 Init-only Lean 4.36.0 theorems including focus_sample_dual_plus_single, dual_band_variable_partition, and near_ir_wavelength_ratio_square (ALL_ZERO_BAD)
