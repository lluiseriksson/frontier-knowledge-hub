# Global well-posedness and scattering for defocusing nonlinear Schrödinger equations on R^2 at almost critical regularity (`arXiv:2612.17276`)

- **Cycle:** `#3505` | **Contrib:** `#27260` | **Sweep:** `#30411`
- **Opportunity ID:** `OPP-2026-12-11-30316`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_planar_power_nls_scattering.py`](./verify_planar_power_nls_scattering.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=9e37a20382437eba77ea82f96f9eb798f0d77bfd0bb3aa2f2a8be25088753ef7`
- **Lean 4.36.0 Module:** [`PlanarPowerNlsScattering.lean`](./PlanarPowerNlsScattering.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies 2D defocusing power NLS scaling invariance critical index s_c = 1 - 1/kappa for integer kappa >= 2, modified energy exponent 2*kappa + 2 >= 6, bootstrap frequency bounds L^{-1/(2*kappa)} & N^{-5/4}, and 2*kappa-factor AM-GM inequality.

- Verified 3 exact-Q dispersive-PDE suites confirming critical scaling s_c = 1 - 1/kappa, bootstrap exponent hierarchy, and 2*kappa-product AM-GM inequality
- Formalized 20 Init-only Lean 4.36.0 theorems including crit_regularity_monotone_cleared, energy_exponent_even_ge_six, and subcritical_regularity_margin (ALL_ZERO_BAD)
