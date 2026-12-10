# Sweep #29382 — An Excess of Gaia Giant Planets in Systems of Small Inner Planets (`arXiv:2612.15481`, Cycle #3366)

- **Date:** 2026-12-10
- **Paper:** *An Excess of Gaia Giant Planets in Systems of Small Inner Planets*, `arXiv:2612.15481` (`Earth and Planetary Astrophysics (astro-ph.EP)`)
- **Contribution:** [#26301 — `contributions/2026-12-10_gaia_giant_planet_excess/NOTE.md`](../contributions/2026-12-10_gaia_giant_planet_excess/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-29287` | **Verifier SHA-256:** `62093746ff91e11d0525de9a240e1c5c3d50f3c9840d922a521deef54a826dab`
- **Verification:** **CLEAN PASS** — `python -W error verify_gaia_giant_planet_excess.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GaiaGiantPlanetExcess.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q exoplanet astrometry suites confirming Gaia outer-giant enhancement ratios, hypergeometric likelihood odds, and binary dilution bounds
- Formalized 20 Init-only Lean 4.36.0 theorems including tess_to_control_ratio_exceeds_two, unconditional_vs_no_isp_amplifies, and binary_dilution_strict_above_one (ALL_ZERO_BAD)
