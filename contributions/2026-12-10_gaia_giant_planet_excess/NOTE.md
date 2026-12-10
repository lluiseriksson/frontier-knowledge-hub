# An Excess of Gaia Giant Planets in Systems of Small Inner Planets (`arXiv:2612.15481`)

- **Cycle:** `#3366` | **Contrib:** `#26301` | **Sweep:** `#29382`
- **Opportunity ID:** `OPP-2026-12-10-29287`
- **Domain:** `Earth and Planetary Astrophysics (astro-ph.EP)`
- **Python Verifier (`-W error`):** [`verify_gaia_giant_planet_excess.py`](./verify_gaia_giant_planet_excess.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=62093746ff91e11d0525de9a240e1c5c3d50f3c9840d922a521deef54a826dab`
- **Lean 4.36.0 Module:** [`GaiaGiantPlanetExcess.lean`](./GaiaGiantPlanetExcess.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies TESS vs control outer-giant enhancement ratio 35/13 (~2.69), hypergeometric matched-control odds equivalence R/(R + n_s) = 27/127 & R' = 108/23 > R (eq:likelihood), and binary companion dilution R = 1/(1 - F) (eq:close_comp_enh).

- Verified 3 exact-Q exoplanet astrometry suites confirming Gaia outer-giant enhancement ratios, hypergeometric likelihood odds, and binary dilution bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including tess_to_control_ratio_exceeds_two, unconditional_vs_no_isp_amplifies, and binary_dilution_strict_above_one (ALL_ZERO_BAD)
