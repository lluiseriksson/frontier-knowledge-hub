# Sweep #23677 — A new method for multigroup radiation transport and photochemistry implemented in Quokka (`arXiv:2612.10490`, Cycle #2556)

- **Date:** 2026-12-09
- **Paper:** *A new method for multigroup radiation transport and photochemistry implemented in Quokka*, `arXiv:2612.10490` (`Radiation Hydrodynamics, Multigroup Transport & Photochemistry (astro-ph.IM)`)
- **Contribution:** [#21446 — `contributions/2026-12-09_multigroup_rhd_lo_hi_split/NOTE.md`](../contributions/2026-12-09_multigroup_rhd_lo_hi_split/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-09-23582` | **Verifier SHA-256:** `e449114c822c549659075e837b1c1947b0e71b48bba08cbcf51871c767969e13`
- **Verification:** **CLEAN PASS** — `python -W error verify_multigroup_rhd_lo_hi_split.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true MultigroupRhdLoHiSplit.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q four-force energy conservation, Planck equilibrium cancellation, and Eddington flux limit checks
- Formalized 20 Init-only Lean 4.36.0 theorems including planck_equilibrium_zero, planck_emission_factor, and flux_limit_slack_nonneg (ALL_ZERO_BAD)
