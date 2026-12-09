# Sweep #22160 — Inner-Outer Orbital Alignment from Gaia DR4: Only Hot Singles Show Large Mutual Inclinations with Cold Jupiters (`arXiv:2612.10883`, Cycle #2373)

- **Date:** 2026-12-09
- **Paper:** *Inner-Outer Orbital Alignment from Gaia DR4: Only Hot Singles Show Large Mutual Inclinations with Cold Jupiters*, `arXiv:2612.10883` (`Gaia DR4 Exoplanet Mutual Inclinations & Chi-Squared Fitting (astro-ph.EP)`)
- **Contribution:** [#20109 — `contributions/2026-12-09_gaia_retrograde_inclination/NOTE.md`](../contributions/2026-12-09_gaia_retrograde_inclination/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-22190` | **Verifier SHA-256:** `17ae92ba5b67b2f9eadbfd5bdefe0aabca431596131e8a8c48c75ab83a0efc3a`
- **Verification:** **CLEAN PASS** — `python -W error verify_gaia_retrograde_inclination.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GaiaRetrogradeInclination.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q retrograde mirror invariance, chi-squared drop positivity, and coplanar/retrograde zero checks
- Formalized 20 Init-only Lean 4.36.0 theorems including phiMin_mirror_in, phiMin_mirror_out, and phiMin_symm (ALL_ZERO_BAD)
