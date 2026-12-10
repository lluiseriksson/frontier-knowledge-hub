# Sweep #27299 — Gyroradius-Selective Turbulent Screening of Impurities (`arXiv:2612.09135`, Cycle #3063)

- **Date:** 2026-12-10
- **Paper:** *Gyroradius-Selective Turbulent Screening of Impurities*, `arXiv:2612.09135` (`Plasma Physics (physics.plasm-ph)`)
- **Contribution:** [#24578 — `contributions/2026-12-10_gyroradius_screen/NOTE.md`](../contributions/2026-12-10_gyroradius_screen/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-27204` | **Verifier SHA-256:** `486d0dd44b69e8a5223eadfed57318889dc1277739080cd2243d8a465f5c3cdf`
- **Verification:** **CLEAN PASS** — `python -W error verify_gyroradius_screen.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true GyroradiusImpurityScreen.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q transport suites confirming exact zero-flux balance Gamma_Z/n_Z = 0 at PF=29/10, Z=5,6,40 gyroradius ratios, and zero-mean Maxwellian factor
- Formalized 20 Init-only Lean 4.36.0 theorems including zero_flux_balance_cleared, outward_screening_positive_pf, and heavy_impurity_charge_monotone (ALL_ZERO_BAD)
