# Sweep #18193 — Pais-Uhlenbeck Bi-Hamiltonian Clifford Algebra (`arXiv:2612.07191`, Cycle #1521)

- **Date:** 2026-12-08
- **Paper:** *Bi-Hamiltonian Deformations of the Pais-Uhlenbeck Model*, `arXiv:2612.07191` (`Mathematical Physics / Bi-Hamiltonian Systems & Clifford Algebras (math-ph, nlin.SI)`)
- **Contribution:** [#17021 — `contributions/2026-12-08_pais_uhlenbeck_bihamiltonian_cl/NOTE.md`](../contributions/2026-12-08_pais_uhlenbeck_bihamiltonian_cl/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-08-18223` | **Lemma ID:** `LEM-2026-12-08-333316880`
- **Verification:** **CLEAN PASS** — python -W error verify_pais_uhlenbeck_bihamiltonian_cl.py -> CHECKS=252/252, OVERALL: ALL PASS; lean -DwarningAsError=true PaisUhlenbeckBihamiltonianCl.lean -> 20 theorems, 0 sorry, 0 classical/quotient axioms (SHA-256 `c7e00f4bc18d30219bc25feb5753cdd65b8c225ba6c3fb61151850d8e08ea5fb`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
Exact verification of all 4 constant Poisson structures J_1..J_4 obeying compatibility A*J_i + J_i*A^T = 0 with Gamma^2 = -I
Exact Clifford generators R_{ij} = J_j^{-1}*J_i in Cl_{1,2}/Cl_{3,0}, central Gamma = R_{12}*R_{13}*R_{14}, and trace metric diag(+1,+1,+1,-1,-1,-1)
Exact so(2,1) + u(1) bracket closure, Casimir identity (omega^2/4)*L^2 = H_2^2 - H_1^2 - H_3^2 = H_4^2, and Cayley-Hamilton recursion R_g^2 - 2*c1*R_g + rho^2*I = 0
