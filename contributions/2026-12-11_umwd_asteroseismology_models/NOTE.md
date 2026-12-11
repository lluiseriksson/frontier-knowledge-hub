# Ultramassive white dwarf models for asteroseismology (`arXiv:2612.15407`)

- **Cycle:** `#3433` | **Contrib:** `#26803` | **Sweep:** `#29894`
- **Opportunity ID:** `OPP-2026-12-11-29799`
- **Domain:** `Solar and Stellar Astrophysics (astro-ph.SR)`
- **Python Verifier (`-W error`):** [`verify_umwd_asteroseismology_models.py`](./verify_umwd_asteroseismology_models.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=540ed651c51e1717a04828ffcdf0f28fd0f43760174e1035c4b787f01712e4e7`
- **Lean 4.36.0 Module:** [`UmdwAsteroseismologyModels.lean`](./UmdwAsteroseismologyModels.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies asymptotic g-mode period spacing squared ratios (Delta Pi_1 / Delta Pi_2)^2 = 3 & (Delta Pi_1 / Delta Pi_3)^2 = 6 (eq:aps), Ledoux chemical-gradient stabilization B >= 0 turning Schwarzschild-unstable zones positive (eq:bv, eq:BLedoux), and ONe vs CO crystallization Coulomb scaling across 1.05..1.29 M_sun.

- Verified 3 exact-Q white-dwarf asteroseismology suites confirming g-mode spacing ratios, Ledoux buoyancy stabilization, and ONe vs CO Z^5 crystallization gap
- Formalized 20 Init-only Lean 4.36.0 theorems including ledoux_stabilizes_convection, gmode_spacing_decreases_with_ell, and asymptotic_gmode_dipole_quadrupole_sq (ALL_ZERO_BAD)
