# Sweep #30902 — Stellar streams as a way to classify the tiniest satellites of the Milky Way (`arXiv:2612.17222`, Cycle #3551)

- **Date:** 2026-12-11
- **Paper:** *Stellar streams as a way to classify the tiniest satellites of the Milky Way*, `arXiv:2612.17222` (`Astrophysics of Galaxies (astro-ph.GA)`)
- **Contribution:** [#27666 — `contributions/2026-12-11_u1_umaiii_stellar_stream/NOTE.md`](../contributions/2026-12-11_u1_umaiii_stellar_stream/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30362` | **Verifier SHA-256:** `ecbf1c989f2064aacf8ba236d7414f132f2f5e7f9574dc67e7d46fe0fabc1162`
- **Verification:** **CLEAN PASS** — `python -W error verify_u1_umaiii_stellar_stream.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true U1UmaIiiStellarStream.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q galactic-dynamics suites confirming Jacobi tidal scaling under mass/radius shifts, LMC 7/10 reduction, and +/- 3 deg stream observability
- Formalized 20 Init-only Lean 4.36.0 theorems including kick_velocity_upper_bound, lmc_mass_lower_scaled, and stream_cone_width_six_deg (ALL_ZERO_BAD)
