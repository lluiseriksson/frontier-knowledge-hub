# Sweep #27296 — Constraints on Interacting Viscous Dark Matter in w0waCDM Universe (`arXiv:2612.09140`, Cycle #3060)

- **Date:** 2026-12-10
- **Paper:** *Constraints on Interacting Viscous Dark Matter in w0waCDM Universe*, `arXiv:2612.09140` (`Cosmology & General Relativity (astro-ph.CO; gr-qc)`)
- **Contribution:** [#24575 — `contributions/2026-12-10_viscous_dm_cdm/NOTE.md`](../contributions/2026-12-10_viscous_dm_cdm/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27201` | **Verifier SHA-256:** `2a7f9191371f43d46236ed3f5e058e02db02a2004078ddf68ca801a4ba630d9b`
- **Verification:** **CLEAN PASS** — `python -W error verify_viscous_dm_cdm.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true ViscousDarkMatterCDM.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q cosmological continuity suites confirming CPL evolution monotonicity, viscous bulk source cancellation, and Omega_r*(1+z_eq) = Omega_m
- Formalized 20 Init-only Lean 4.36.0 theorems including interaction_term_cancels_in_total_dark, cpl_monotone_for_neg_wa, and viscosity_source_nonneg (ALL_ZERO_BAD)
