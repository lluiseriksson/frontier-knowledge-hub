# Sweep #30878 — A Global Census of the M81 Group Stellar Halo out to the Virial Radius with Euclid (`arXiv:2612.17248`, Cycle #3527)

- **Date:** 2026-12-11
- **Paper:** *A Global Census of the M81 Group Stellar Halo out to the Virial Radius with Euclid*, `arXiv:2612.17248` (`Astrophysics of Galaxies (astro-ph.GA)`)
- **Contribution:** [#27642 — `contributions/2026-12-11_euclid_m81_stellar_halo_census/NOTE.md`](../contributions/2026-12-11_euclid_m81_stellar_halo_census/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30338` | **Verifier SHA-256:** `fb704f51e906b0cc995918ad6d79ce2ba9e529fb58363952df2680477fa763b1`
- **Verification:** **CLEAN PASS** — `python -W error verify_euclid_m81_stellar_halo_census.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true EuclidM81StellarHaloCensus.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q Euclid-survey suites confirming 85%/90% RGB selection metrics, M81/M82 morphological bounds, and Poisson+clustering variance quadrature
- Formalized 20 Init-only Lean 4.36.0 theorems including bg_variance_exceeds_shot_noise, cold_gas_vs_star_tidal_50x, and m82_slope_steep_upper_bound (ALL_ZERO_BAD)
