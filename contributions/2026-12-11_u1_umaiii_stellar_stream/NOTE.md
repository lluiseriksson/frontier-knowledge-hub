# Stellar streams as a way to classify the tiniest satellites of the Milky Way (`arXiv:2612.17222`)

- **Cycle:** `#3551` | **Contrib:** `#27666` | **Sweep:** `#30902`
- **Opportunity ID:** `OPP-2026-12-11-30362`
- **Domain:** `Astrophysics of Galaxies (astro-ph.GA)`
- **Python Verifier (`-W error`):** [`verify_u1_umaiii_stellar_stream.py`](./verify_u1_umaiii_stellar_stream.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=ecbf1c989f2064aacf8ba236d7414f132f2f5e7f9574dc67e7d46fe0fabc1162`
- **Lean 4.36.0 Module:** [`U1UmaIiiStellarStream.lean`](./U1UmaIiiStellarStream.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies UNIONS1/Ursa Major III N-body tidal-stream scaling (eq:tid_rad, IMF breakpoints, v_kick fallback): cleared Jacobi tidal law 2 * r_t^3 * V_G^2 = G * M_c * R_G^2, 30% MW+LMC mass-threshold reduction, and >= 2,600 M_sun / >= 80 stream stars within +/- 3 deg.

- Verified 3 exact-Q galactic-dynamics suites confirming Jacobi tidal scaling under mass/radius shifts, LMC 7/10 reduction, and +/- 3 deg stream observability
- Formalized 20 Init-only Lean 4.36.0 theorems including kick_velocity_upper_bound, lmc_mass_lower_scaled, and stream_cone_width_six_deg (ALL_ZERO_BAD)
