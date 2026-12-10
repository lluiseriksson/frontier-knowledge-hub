# Exponential stability of three-dimensional compressible nematic flows in bounded domains (`arXiv:2612.09465`)

- **Cycle:** `#2943` | **Contrib:** `#24088` | **Sweep:** `#26734`
- **Opportunity ID:** `OPP-2026-12-10-26639`
- **Domain:** `Analysis of PDEs (math.AP)`
- **Python Verifier (`-W error`):** [`verify_nematic_stability.py`](./verify_nematic_stability.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=c46505980383895f999e4b5ded619d57771aaa358dd5b032d11c107dc1650a6a`
- **Lean 4.36.0 Module:** [`CompressibleNematicStability.lean`](./CompressibleNematicStability.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies Pythagorean unit-director tension split |Delta d|^2 = |Delta d + |grad d|^2 d|^2 + |grad d|^4 eq:tension-split, Ericksen-Leslie transport-tension cancellation eq:model, and compressible Stokes dissipation ellipticity.

- Verified 3 exact-Q vector calculus suites covering harmonic-map tension orthogonality, director transport energy balance, and Lame viscosity positivity
- Formalized 20 Init-only Lean 4.36.0 theorems including tension_split_pythagorean_identity, lame_stokes_pos, and dissipation_pointwise_nonneg (ALL_ZERO_BAD)
