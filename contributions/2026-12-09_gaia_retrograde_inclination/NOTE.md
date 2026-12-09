# Inner-Outer Orbital Alignment from Gaia DR4: Only Hot Singles Show Large Mutual Inclinations with Cold Jupiters (`arXiv:2612.10883`)

- **Cycle:** `#2373` | **Contrib:** `#20109` | **Sweep:** `#22160`
- **Opportunity ID:** `OPP-2026-12-09-22190`
- **Domain:** `Gaia DR4 Exoplanet Mutual Inclinations & Chi-Squared Fitting (astro-ph.EP)`
- **Python Verifier (`-W error`):** [`verify_gaia_retrograde_inclination.py`](./verify_gaia_retrograde_inclination.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=17ae92ba5b67b2f9eadbfd5bdefe0aabca431596131e8a8c48c75ab83a0efc3a`
- **Lean 4.36.0 Module:** [`lean/GaiaRetrogradeInclination.lean`](./lean/GaiaRetrogradeInclination.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Gaia DR4 mutual inclination Phi_min mirror symmetry under 180-deg prograde/retrograde reflection and orbital exchange symmetry.

- Verified 3 exact-Q retrograde mirror invariance, chi-squared drop positivity, and coplanar/retrograde zero checks
- Formalized 20 Init-only Lean 4.36.0 theorems including phiMin_mirror_in, phiMin_mirror_out, and phiMin_symm (ALL_ZERO_BAD)
