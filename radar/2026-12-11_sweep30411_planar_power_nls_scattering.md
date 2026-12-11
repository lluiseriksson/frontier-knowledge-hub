# Sweep #30411 — Global well-posedness and scattering for defocusing nonlinear Schrödinger equations on R^2 at almost critical regularity (`arXiv:2612.17276`, Cycle #3505)

- **Date:** 2026-12-11
- **Paper:** *Global well-posedness and scattering for defocusing nonlinear Schrödinger equations on R^2 at almost critical regularity*, `arXiv:2612.17276` (`Analysis of PDEs (math.AP)`)
- **Contribution:** [#27260 — `contributions/2026-12-11_planar_power_nls_scattering/NOTE.md`](../contributions/2026-12-11_planar_power_nls_scattering/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-11-30316` | **Verifier SHA-256:** `9e37a20382437eba77ea82f96f9eb798f0d77bfd0bb3aa2f2a8be25088753ef7`
- **Verification:** **CLEAN PASS** — `python -W error verify_planar_power_nls_scattering.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true PlanarPowerNlsScattering.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q dispersive-PDE suites confirming critical scaling s_c = 1 - 1/kappa, bootstrap exponent hierarchy, and 2*kappa-product AM-GM inequality
- Formalized 20 Init-only Lean 4.36.0 theorems including crit_regularity_monotone_cleared, energy_exponent_even_ge_six, and subcritical_regularity_margin (ALL_ZERO_BAD)
