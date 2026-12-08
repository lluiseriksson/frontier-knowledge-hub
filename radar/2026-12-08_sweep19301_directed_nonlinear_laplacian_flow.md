# Sweep #19301 — Directed Wardrop Equilibrium Newton Jacobians as Active Symmetric Graph Laplacians (`arXiv:2612.08015`, Cycle #1739)

- **Date:** 2026-12-08
- **Paper:** *A Near-Linear-Time Solver for Bilevel Congestion Network Design via Directed Nonlinear Laplacian Flow*, `arXiv:2612.08015` (`Optimization, Network Equilibrium & Graph Laplacians (math.OC, cs.DS)`)
- **Contribution:** [#17910 — `contributions/2026-12-08_directed_nonlinear_laplacian_flow/NOTE.md`](../contributions/2026-12-08_directed_nonlinear_laplacian_flow/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-19331` | **Lemma ID:** `LEM-2026-12-08-333317098`
- **Verification:** **CLEAN PASS** — python -W error verify_directed_nonlinear_laplacian_flow.py -> CHECKS=21/21, OVERALL: ALL PASS; lean -DwarningAsError=true DirectedNonlinearLaplacianFlow.lean -> 20 theorems, 0 sorry, ALL_ZERO_BAD (SHA-256 `3cb8acf2607d3892eb2cd49622ebb2426e720d9faa9230906d317f4c3c427a2e`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Verified Proposition prop:laplacian on 4-node Braess diamond network: J = B diag(rho') B^T identically matches symmetric PSD rank-one sum over active arcs while dead-zone arcs vanish
Verified orientation-reversal invariance of J, constant-vector nullspace J*1 = 0, Kirchhoff demand balance sum d = 0, and rational softplus log(2) > 0.69 smoothing positivity
Formalized orientation-reversal invariance (xt - xh)^2 = (xh - xt)^2, rank-one PSD, dead-zone conductance cutoff, Kirchhoff cancellation, and toll shift conservation across 20 Lean 4.36.0 theorems
