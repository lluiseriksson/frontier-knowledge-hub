# Storms are Brewing in Orion: A First Look at Variability Results from a Sample of Young Substellar Worlds (`arXiv:2612.17150`)

- **Cycle:** `#3584` | **Contrib:** `#27699` | **Sweep:** `#30935`
- **Opportunity ID:** `OPP-2026-12-11-30395`
- **Domain:** `Earth and Planetary Astrophysics (astro-ph.EP); Solar and Stellar Astrophysics (astro-ph.SR)`
- **Python Verifier (`-W error`):** [`verify_jwst_orion_substellar_variability.py`](./verify_jwst_orion_substellar_variability.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d20aa232567bcd1585c1ea60337cfe5a01ae2ab3a41881fa3c6523a16ebce446`
- **Lean 4.36.0 Module:** [`JwstOrionSubstellarVariability.lean`](./JwstOrionSubstellarVariability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies JWST GO 8155 Orion ~1 Myr substellar variability census (eq:matern, 1.6 & 2.5 um): 36 dual-band + 15 single-band = 51 focus targets, 29/36 variable & 14/29 periodic down to 2.9 M_Jup, and Matern-3/2 kernel bound (1+u)*exp(-u) < 1.

- Verified 3 exact-Q exoplanet/brown-dwarf suites confirming GO 8155 sample partitions (51 total, 29 var, 14 periodic), 25/16 band ratio, and Matern-3/2 decay
- Formalized 20 Init-only Lean 4.36.0 theorems including focus_sample_dual_plus_single, dual_band_variable_partition, and near_ir_wavelength_ratio_square (ALL_ZERO_BAD)
