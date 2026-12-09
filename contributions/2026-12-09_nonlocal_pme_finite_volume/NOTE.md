# Finite-volume schemes for the Porous-Medium Equation with non-local pressure (`arXiv:2612.10132`)

- **Cycle:** `#2682` | **Contrib:** `#21917` | **Sweep:** `#24248`
- **Opportunity ID:** `OPP-2026-12-09-24153`
- **Domain:** `Numerical Analysis & PDEs, Nonlocal Porous-Medium Finite-Volume Schemes (math.NA, math.AP)`
- **Python Verifier (`-W error`):** [`verify_nonlocal_pme_finite_volume.py`](./verify_nonlocal_pme_finite_volume.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=5091d786466a94196c7de33a613c4904d782fc31a8462606176c9e6d0f725b41`
- **Lean 4.36.0 Module:** [`lean/NonlocalPmeFiniteVolume.lean`](./lean/NonlocalPmeFiniteVolume.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies conservative finite-volume flux telescoping sum(Rho^{n+1}) = sum(Rho^n), spectral interpolation, and discrete HLS exponent 1/q = 1/p - 2s/d.

- Verified 3 exact-Q finite-volume mass conservation steps, nonnegativity preservation, spectral convex interpolation, and discrete HLS index q = 6
- Formalized 20 Init-only Lean 4.36.0 theorems including conservative_mass_three_cells, spectral_interpolation_between, and flux_antisymmetric (ALL_ZERO_BAD)
