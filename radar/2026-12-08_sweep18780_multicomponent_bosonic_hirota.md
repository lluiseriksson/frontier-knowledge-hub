# Sweep #18780 — Level -1 Multicomponent Bosonic Hierarchies & Exact Hirota Equations for Affine/Toroidal sl_n (`arXiv:2612.10908`, Cycle #1663)

- **Date:** 2026-12-08
- **Paper:** *Multicomponent bosonic hierarchies associated with affine and toroidal Lie algebras of type A*, `arXiv:2612.10908` (`Integrable Systems, Affine & Toroidal Lie Algebras & Vertex Algebras (math-ph, nlin.SI)`)
- **Contribution:** [#17513 — `contributions/2026-12-08_multicomponent_bosonic_hirota/NOTE.md`](../contributions/2026-12-08_multicomponent_bosonic_hirota/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18810` | **Lemma ID:** `LEM-2026-12-08-333317022`
- **Verification:** **CLEAN PASS** — python -W error verify_multicomponent_bosonic_hirota.py -> TOTAL_CHECKS=1942, OVERALL: ALL PASS; lean -DwarningAsError=true MulticomponentBosonicHirota.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `431007dc3e6ae0b30f27eddaa382154d617d00b7b733c2785d701a9685db3faa`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q-matrix verification of periodic sl_n embedding iota_n (n=2,3, 1276 checks) confirming bracket isomorphism and Kac-Peterson 2-cocycle omega(A,B) = m delta tr(XY)
Exact rank-8 lattice superalgebra cocycle verification (605 checks) alongside Schur convolution identities and affine time-reduction operator D_k annihilating difference coordinates
Exact Q[x,y,z,eta] verification of logarithmic Hirota rewrites, tau_1=x, tau_0=1 solutions (k=0,1), and explicit orbit tau-function families alongside 20 Lean 4.36.0 theorems
