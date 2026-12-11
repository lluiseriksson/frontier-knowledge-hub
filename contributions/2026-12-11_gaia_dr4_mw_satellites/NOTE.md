# Testing Milky Way Satellite Candidates Identified in Legacy Surveys Imaging with Gaia DR4 Proper Motions (`arXiv:2612.17300`)

- **Cycle:** `#3485` | **Contrib:** `#27240` | **Sweep:** `#30391`
- **Opportunity ID:** `OPP-2026-12-11-30296`
- **Domain:** `Astrophysics of Galaxies (astro-ph.GA)`
- **Python Verifier (`-W error`):** [`verify_gaia_dr4_mw_satellites.py`](./verify_gaia_dr4_mw_satellites.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=67f2cedd7d2ea6cbeda0301f5b3e542e6cacabfb0a6242500cd66d09abe0ac9d`
- **Lean 4.36.0 Module:** [`GaiaDr4MwSatellites.lean`](./GaiaDr4MwSatellites.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Gaia DR4 <=2/300 aperture false-positive criterion predicting 1760/2303 < 1 background match across 160 Legacy DR11 candidates (11/2303 = 0.48% held-out peak rate), 59/96 known-satellite & 3+2+3=8 candidate partitions, and new dwarf distances 81/68/10-14 kpc.

- Verified 3 exact-Q Gaia-DR4 astrometry suites confirming <1 predicted false positive on 160 candidates, 59/96 & 8-candidate counts, and 81/68/10-14 kpc size hierarchy
- Formalized 20 Init-only Lean 4.36.0 theorems including predicted_false_positives_lt_one, known_recovery_exceeds_three_fifths, and new_candidates_radii_ordered (ALL_ZERO_BAD)
