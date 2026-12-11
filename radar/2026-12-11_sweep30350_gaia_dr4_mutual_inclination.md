# Sweep #30350 — Nearly coplanar orbits of giant planets with periods between one month and a century, from Gaia DR4 and Hipparcos (`arXiv:2612.15394`, Cycle #3444)

- **Date:** 2026-12-11
- **Paper:** *Nearly coplanar orbits of giant planets with periods between one month and a century, from Gaia DR4 and Hipparcos*, `arXiv:2612.15394` (`Earth and Planetary Astrophysics (astro-ph.EP)`)
- **Contribution:** [#27199 — `contributions/2026-12-11_gaia_dr4_mutual_inclination/NOTE.md`](../contributions/2026-12-11_gaia_dr4_mutual_inclination/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30255` | **Verifier SHA-256:** `c50129b826cc050edc58a2f6fc53f9a58dfd1b9d30e86b48ade693b41de96358`
- **Verification:** **CLEAN PASS** — `python -W error verify_gaia_dr4_mutual_inclination.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GaiaDr4MutualInclination.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Gaia+Hipparcos astrometry suites confirming exact unit-norm h_hat & mutual inclination dot product, Kepler period-cubed law, and 9.6 deg Fisher width
- Formalized 20 Init-only Lean 4.36.0 theorems including hvec_unit_norm_identity, mutual_inclination_dot_identity, and barycentric_semimajor_lt_planet (ALL_ZERO_BAD)
