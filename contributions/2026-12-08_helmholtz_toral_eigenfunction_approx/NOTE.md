# Extension properties of solutions to the Helmholtz equation in R^3 and approximation by rescaled toral eigenfunctions (`arXiv:2612.11219`)

- **Cycle:** `#1975` | **Contrib:** `#18486` | **Sweep:** `#19982`
- **Opportunity ID:** `OPP-2026-12-08-20012`
- **Domain:** `Analysis of PDEs & Harmonic Approximation (math.AP)`
- **Python Verifier (`-W error`):** [`verify_helmholtz_toral_eigenfunction_approx.py`](./verify_helmholtz_toral_eigenfunction_approx.py) — `CHECKS=91`, `OVERALL: ALL PASS`, `CERT_SHA256=a35fd0255f00348558742374bb50cb30c90a30a61d52ec02c98b4b77de1ce6ee`
- **Lean 4.36.0 Module:** [`lean/HelmholtzToralEigenfunctionApprox.lean`](./lean/HelmholtzToralEigenfunctionApprox.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Approximates 3D Helmholtz solutions via rescaled toral Laplacian eigenfunctions on Legendre three-square shells |k|^2 = k1^2 + k2^2 + k3^2.

- Verified 91 exact-Q Legendre 3-square 4^a(8b+7) shell checks, rescaled eigenvalue identities, and Walsh lattice orthogonality
- Formalized 20 Init-only Lean 4.36.0 theorems including waveNormSq3_scale, waveNormSq3_cyclic, and rescaledEig_nonneg (ALL_ZERO_BAD)
