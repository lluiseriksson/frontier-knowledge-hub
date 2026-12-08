# Sweep #21147 — Multiplicity of the second Dirichlet eigenvalue and the nodal line conjecture on simply connected plane domains (`arXiv:2612.11171`, Cycle #2250)

- **Date:** 2026-12-08
- **Paper:** *Multiplicity of the second Dirichlet eigenvalue and the nodal line conjecture on simply connected plane domains*, `arXiv:2612.11171` (`Dirichlet Spectral Geometry & Payne Nodal Line Conjecture (math.AP, math.SP)`)
- **Contribution:** [#19186 — `contributions/2026-12-08_dirichlet_harmonic_nodal_polynomials/NOTE.md`](../contributions/2026-12-08_dirichlet_harmonic_nodal_polynomials/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-21177` | **Verifier SHA-256:** `a9fcafa3ebc2f80998e0deb4c1ec358b612d840f09873d9a8f0488380b346366`
- **Verification:** **CLEAN PASS** — `python -W error verify_dirichlet_harmonic_nodal_polynomials.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true DirichletHarmonicNodalPolynomials.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q harmonic expansion cases confirming P_k^2 + Q_k^2 = (x^2 + y^2)^k (k=2,3) and discrete Laplacian vanishing
- Formalized 20 Init-only Lean 4.36.0 theorems including harmP2_norm_eq_rad4, harmP2_scale, and harmP2_diag (ALL_ZERO_BAD)
