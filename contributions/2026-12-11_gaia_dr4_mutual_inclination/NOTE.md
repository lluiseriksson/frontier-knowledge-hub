# Nearly coplanar orbits of giant planets with periods between one month and a century, from Gaia DR4 and Hipparcos (`arXiv:2612.15394`)

- **Cycle:** `#3444` | **Contrib:** `#27199` | **Sweep:** `#30350`
- **Opportunity ID:** `OPP-2026-12-11-30255`
- **Domain:** `Earth and Planetary Astrophysics (astro-ph.EP)`
- **Python Verifier (`-W error`):** [`verify_gaia_dr4_mutual_inclination.py`](./verify_gaia_dr4_mutual_inclination.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c50129b826cc050edc58a2f6fc53f9a58dfd1b9d30e86b48ade693b41de96358`
- **Lean 4.36.0 Module:** [`GaiaDr4MutualInclination.lean`](./GaiaDr4MutualInclination.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies exact 3D angular-momentum unit norm ||h_hat||^2 = 1 (eq:hvec) & mutual inclination cos Phi = h1 . h2 = cos i1 cos i2 + sin i1 sin i2 cos(Omega1 - Omega2) (eqmutincl), barycentric semi-major axis a_* < a & Kepler 3rd law scaling (eq:massratio), and 39-system (23 Hipparcos) 9.6 deg Fisher width.

- Verified 3 exact-Q Gaia+Hipparcos astrometry suites confirming exact unit-norm h_hat & mutual inclination dot product, Kepler period-cubed law, and 9.6 deg Fisher width
- Formalized 20 Init-only Lean 4.36.0 theorems including hvec_unit_norm_identity, mutual_inclination_dot_identity, and barycentric_semimajor_lt_planet (ALL_ZERO_BAD)
