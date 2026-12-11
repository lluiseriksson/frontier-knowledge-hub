# Physical inference of superluminous supernovae with energy-conserving flexible spectral energy distributions (`arXiv:2612.17176`)

- **Cycle:** `#3573` | **Contrib:** `#27688` | **Sweep:** `#30924`
- **Opportunity ID:** `OPP-2026-12-11-30384`
- **Domain:** `High Energy Astrophysical Phenomena (astro-ph.HE); Instrumentation and Methods for Astrophysics (astro-ph.IM)`
- **Python Verifier (`-W error`):** [`verify_superluminous_supernova_seds.py`](./verify_superluminous_supernova_seds.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=d6b9b7cbc2cbf8c9d6fe611d5dfbdb91dcad6b459db41086623ba2a193ea70bc`
- **Lean 4.36.0 Module:** [`SuperluminousSupernovaSeds.lean`](./SuperluminousSupernovaSeds.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies SLSN flexible-SED Bayesian inference & magnetar energetics across 154 objects (eq:engineinput, eq:sed, eq:decomposition): n = 3 spin-down total energy E_in = ((n-1)/2)*L_0*tau_sd, 144/154 flexible-SED preference, 88 CSM + 66 magnetar + 0 radioactive split, and +32% M_ej scaling.

- Verified 3 exact-Q supernova-inference suites confirming magnetar braking energetics, 154-object model-selection counts, and 3000 A SED normalization
- Formalized 20 Init-only Lean 4.36.0 theorems including population_engine_partition, ejecta_mass_boost_33_25, and inverse_square_flux_denom_pos (ALL_ZERO_BAD)
