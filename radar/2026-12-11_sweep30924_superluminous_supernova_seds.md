# Sweep #30924 — Physical inference of superluminous supernovae with energy-conserving flexible spectral energy distributions (`arXiv:2612.17176`, Cycle #3573)

- **Date:** 2026-12-11
- **Paper:** *Physical inference of superluminous supernovae with energy-conserving flexible spectral energy distributions*, `arXiv:2612.17176` (`High Energy Astrophysical Phenomena (astro-ph.HE); Instrumentation and Methods for Astrophysics (astro-ph.IM)`)
- **Contribution:** [#27688 — `contributions/2026-12-11_superluminous_supernova_seds/NOTE.md`](../contributions/2026-12-11_superluminous_supernova_seds/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30384` | **Verifier SHA-256:** `d6b9b7cbc2cbf8c9d6fe611d5dfbdb91dcad6b459db41086623ba2a193ea70bc`
- **Verification:** **CLEAN PASS** — `python -W error verify_superluminous_supernova_seds.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true SuperluminousSupernovaSeds.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q supernova-inference suites confirming magnetar braking energetics, 154-object model-selection counts, and 3000 A SED normalization
- Formalized 20 Init-only Lean 4.36.0 theorems including population_engine_partition, ejecta_mass_boost_33_25, and inverse_square_flux_denom_pos (ALL_ZERO_BAD)
