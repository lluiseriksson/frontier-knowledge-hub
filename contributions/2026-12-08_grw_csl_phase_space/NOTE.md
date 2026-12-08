# Phase-Space Analysis of the GRW and CSL Models (`arXiv:2612.11627`)

- **Cycle:** `#2003` | **Contrib:** `#18514` | **Sweep:** `#20010`
- **Opportunity ID:** `OPP-2026-12-08-20040`
- **Domain:** `Quantum Foundations & Spontaneous Collapse Models (quant-ph)`
- **Python Verifier (`-W error`):** [`verify_grw_csl_phase_space.py`](./verify_grw_csl_phase_space.py) — `CHECKS=8`, `OVERALL: ALL PASS`, `CERT_SHA256=5ae7ef045393ad113428e7e7e51dca8c3d4caf546be7d4b76e9f3d21bc803fc6`
- **Lean 4.36.0 Module:** [`lean/GrwCslPhaseSpace.lean`](./lean/GrwCslPhaseSpace.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Proves free Liouville shear invariance of Robertson-Schrodinger determinant Var(x)Var(p) - Cov(x,p)^2, Wigner Cauchy-Schwarz traces, and CSL purity loss.

- Verified 8 exact-Q symplectic covariance evolutions, 2x2 Wigner trace Cauchy bounds, and rational Padé GRW/CSL decoherence purity decay
- Formalized 20 Init-only Lean 4.36.0 theorems including robertson_det_sheared_invariant, shearPos_additive, and shearPos_inverse (ALL_ZERO_BAD)
