# Gyroradius-Selective Turbulent Screening of Impurities (`arXiv:2612.09135`)

- **Cycle:** `#3063` | **Contrib:** `#24578` | **Sweep:** `#27299`
- **Opportunity ID:** `OPP-2026-12-10-27204`
- **Domain:** `Plasma Physics (physics.plasm-ph)`
- **Python Verifier (`-W error`):** [`verify_gyroradius_screen.py`](./verify_gyroradius_screen.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=486d0dd44b69e8a5223eadfed57318889dc1277739080cd2243d8a465f5c3cdf`
- **Lean 4.36.0 Module:** [`GyroradiusImpurityScreen.lean`](./GyroradiusImpurityScreen.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies zero-flux impurity peaking factor PF = -(D_T/D)*(R/L_Ti) - R*V_p/D eq:pf_definition, Z^2 gyroradius mass-to-charge scaling, and Maxwellian energy-gradient weight balance.

- Verified 3 exact-Q transport suites confirming exact zero-flux balance Gamma_Z/n_Z = 0 at PF=29/10, Z=5,6,40 gyroradius ratios, and zero-mean Maxwellian factor
- Formalized 20 Init-only Lean 4.36.0 theorems including zero_flux_balance_cleared, outward_screening_positive_pf, and heavy_impurity_charge_monotone (ALL_ZERO_BAD)
