# Constraints on Interacting Viscous Dark Matter in w0waCDM Universe (`arXiv:2612.09140`)

- **Cycle:** `#3060` | **Contrib:** `#24575` | **Sweep:** `#27296`
- **Opportunity ID:** `OPP-2026-12-10-27201`
- **Domain:** `Cosmology & General Relativity (astro-ph.CO; gr-qc)`
- **Python Verifier (`-W error`):** [`verify_viscous_dm_cdm.py`](./verify_viscous_dm_cdm.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=2a7f9191371f43d46236ed3f5e058e02db02a2004078ddf68ca801a4ba630d9b`
- **Lean 4.36.0 Module:** [`ViscousDarkMatterCDM.lean`](./ViscousDarkMatterCDM.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies CPL equation of state w(a) = w0 + wa*(1-a) eq:cpl, exact +Q/-Q interaction cancellation in coupled viscous dark-sector continuity eq:cont_dm, and baryon/radiation scaling eq:cons_b_r.

- Verified 3 exact-Q cosmological continuity suites confirming CPL evolution monotonicity, viscous bulk source cancellation, and Omega_r*(1+z_eq) = Omega_m
- Formalized 20 Init-only Lean 4.36.0 theorems including interaction_term_cancels_in_total_dark, cpl_monotone_for_neg_wa, and viscosity_source_nonneg (ALL_ZERO_BAD)
