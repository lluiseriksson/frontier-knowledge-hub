# Disorder-induced long-range correlations in wet active matter (`arXiv:2612.09648`)

- **Cycle:** `#2870` | **Contrib:** `#23635` | **Sweep:** `#26216`
- **Opportunity ID:** `OPP-2026-12-10-26121`
- **Domain:** `Statistical & Hydrodynamic Physics, Wet Active Matter (cond-mat.stat-mech)`
- **Python Verifier (`-W error`):** [`verify_disorder_wet_active.py`](./verify_disorder_wet_active.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=b4a97e156a482688f366888675297ad80de9ae92ca9e2235216c62bfdb9dd823`
- **Lean 4.36.0 Module:** [`DisorderWetActiveMatter.lean`](./DisorderWetActiveMatter.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies fluid-swimmer-obstacle force transfer F_fl^tot = F_ext, Fourier Brinkman-Stokes projector idempotency P^2 = P, incompressibility q.v = 0, and crossover nu^2 = eta/gamma.

- Verified 3 exact-Q suites covering Newton third-law momentum conservation, Brinkman-Stokes Fourier solve on |q|^2=9, and viscosity-drag crossover
- Formalized 20 Init-only Lean 4.36.0 theorems including fluid_total_equals_external, incompressible_projector_dot_zero, and brinkman_denom_strict_pos (ALL_ZERO_BAD)
