# Sweep #30391 — Testing Milky Way Satellite Candidates Identified in Legacy Surveys Imaging with Gaia DR4 Proper Motions (`arXiv:2612.17300`, Cycle #3485)

- **Date:** 2026-12-11
- **Paper:** *Testing Milky Way Satellite Candidates Identified in Legacy Surveys Imaging with Gaia DR4 Proper Motions*, `arXiv:2612.17300` (`Astrophysics of Galaxies (astro-ph.GA)`)
- **Contribution:** [#27240 — `contributions/2026-12-11_gaia_dr4_mw_satellites/NOTE.md`](../contributions/2026-12-11_gaia_dr4_mw_satellites/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30296` | **Verifier SHA-256:** `67f2cedd7d2ea6cbeda0301f5b3e542e6cacabfb0a6242500cd66d09abe0ac9d`
- **Verification:** **CLEAN PASS** — `python -W error verify_gaia_dr4_mw_satellites.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GaiaDr4MwSatellites.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Gaia-DR4 astrometry suites confirming <1 predicted false positive on 160 candidates, 59/96 & 8-candidate counts, and 81/68/10-14 kpc size hierarchy
- Formalized 20 Init-only Lean 4.36.0 theorems including predicted_false_positives_lt_one, known_recovery_exceeds_three_fifths, and new_candidates_radii_ordered (ALL_ZERO_BAD)
