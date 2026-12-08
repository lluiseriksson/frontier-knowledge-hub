# Sweep #18199 — Geometric Time-Dependent Kohn-Sham Well-Posedness (`arXiv:2612.07267`, Cycle #1527)

- **Date:** 2026-12-08
- **Paper:** *Well-posedness of the geometric time-dependent Kohn-Sham equations on the torus*, `arXiv:2612.07267` (`Quantum Dynamics & PDE / Time-Dependent DFT & Nash-Moser (math.AP, math-ph)`)
- **Contribution:** [#17027 — `contributions/2026-12-08_geometric_kohn_sham_wellposed/NOTE.md`](../contributions/2026-12-08_geometric_kohn_sham_wellposed/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18229` | **Lemma ID:** `LEM-2026-12-08-333316886`
- **Verification:** **CLEAN PASS** — python -W error verify_geometric_kohn_sham_wellposed.py -> CHECKS=39/39, OVERALL: ALL PASS; lean -DwarningAsError=true GeometricKohnShamWellposed.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `7d97c49ec1ff87c2d6f265d2e4d3ee98b7c88e2f2b8e7a97c9e2bd8aa7c5bde5`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact Q[i] verification of Hermitian idempotent orbital projector P(phi) = I - phi*phi^*/|phi|^2, rank N-1, and G=0 density/kinetic conservation
Exact topological unitary straightening U in U(N) with U^* P(phi) U = I - e_1 e_1^* freezing the degenerate principal symbol
Exact Fourier-mode identity 2*Re(phi^* Delta phi) = Delta(|phi|^2) - 2*|grad phi|^2 and TDDFT Lagrange multiplier W recovery preserving |phi|^2 = rho
