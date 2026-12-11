# A Global Census of the M81 Group Stellar Halo out to the Virial Radius with Euclid (`arXiv:2612.17248`)

- **Cycle:** `#3527` | **Contrib:** `#27642` | **Sweep:** `#30878`
- **Opportunity ID:** `OPP-2026-12-11-30338`
- **Domain:** `Astrophysics of Galaxies (astro-ph.GA)`
- **Python Verifier (`-W error`):** [`verify_euclid_m81_stellar_halo_census.py`](./verify_euclid_m81_stellar_halo_census.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=fb704f51e906b0cc995918ad6d79ce2ba9e529fb58363952df2680477fa763b1`
- **Lean 4.36.0 Module:** [`EuclidM81StellarHaloCensus.lean`](./EuclidM81StellarHaloCensus.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Euclid 90 deg^2 M81 census out to 400 kpc: 85% completeness & 90% purity under Delta_mu < -2.60, M81 halo b/a = 0.82 +/- 0.04 & M82 slope alpha = -4.45 +/- 0.54, 50x cold-gas vs stellar tidal ratio (~50% vs ~1%), and background quadrature variance (eq:bg_scaling).

- Verified 3 exact-Q Euclid-survey suites confirming 85%/90% RGB selection metrics, M81/M82 morphological bounds, and Poisson+clustering variance quadrature
- Formalized 20 Init-only Lean 4.36.0 theorems including bg_variance_exceeds_shot_noise, cold_gas_vs_star_tidal_50x, and m82_slope_steep_upper_bound (ALL_ZERO_BAD)
