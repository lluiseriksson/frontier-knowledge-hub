# A new method for multigroup radiation transport and photochemistry implemented in Quokka (`arXiv:2612.10490`)

- **Cycle:** `#2556` | **Contrib:** `#21446` | **Sweep:** `#23677`
- **Opportunity ID:** `OPP-2026-12-09-23582`
- **Domain:** `Radiation Hydrodynamics, Multigroup Transport & Photochemistry (astro-ph.IM)`
- **Python Verifier (`-W error`):** [`verify_multigroup_rhd_lo_hi_split.py`](./verify_multigroup_rhd_lo_hi_split.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=e449114c822c549659075e837b1c1947b0e71b48bba08cbcf51871c767969e13`
- **Lean 4.36.0 Module:** [`lean/MultigroupRhdLoHiSplit.lean`](./lean/MultigroupRhdLoHiSplit.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies lo-hi multigroup four-force energy conservation, exact LTE Planck balance 4*pi*B_nu - c*E_nu = 0, and flux factor bounds |F_nu| <= c*E_nu.

- Verified 3 exact-Q four-force energy conservation, Planck equilibrium cancellation, and Eddington flux limit checks
- Formalized 20 Init-only Lean 4.36.0 theorems including planck_equilibrium_zero, planck_emission_factor, and flux_limit_slack_nonneg (ALL_ZERO_BAD)
