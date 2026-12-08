# arXiv:2612.07191 — Bi-Hamiltonian Deformations of the Pais–Uhlenbeck Model

- **Authors:** Alexander Felski, Andreas Fring
- **arXiv:** `2612.07191`
- **Contribution ID:** `2026-12-08_pais_uhlenbeck_bihamiltonian_cl`

## Formalized Results
Exact zero-float rational matrix & Lie-algebra verification plus 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. All four constant Poisson structures $J_1, J_2, J_3, J_4$ (`eqs:H4 J4`) of the degenerate Pais–Uhlenbeck oscillator obeying compatibility $A J_i + J_i A^T = 0$ (`eq: J compat`) with flow Jacobian $A = \omega \Gamma^T$ ($\Gamma^2 = -\mathbbm 1$).
2. Exact Clifford generators $R_{ij} = J_j^{-1} J_i$ (`Cl_{1,2}` & `Cl_{3,0}`): $R_{12}^2 = R_{23}^2 = R_{24}^2 = \mathbbm 1$, $R_{13}^2 = R_{14}^2 = R_{34}^2 = -\mathbbm 1$, mutual anticommutation at shared gradients, central imaginary identity $\Gamma = R_{12} R_{13} R_{14}$, and trace metric $B_{ij} = \frac{1}{4}\operatorname{Tr}(E_i E_j) = \mathrm{diag}(+1,+1,+1,-1,-1,-1)$ (`eq: B`).
3. Exact Poisson bracket closure $\mathfrak{so}(2,1) \oplus \mathfrak{u}(1)$ (`eq: so21 brackets`) and quadratic Casimir relation $\frac{1}{4}\omega^2 L^2 = \mathcal H_2^2 - \mathcal H_1^2 - \mathcal H_3^2 = \mathcal H_4^2$ (`eq: HL`).
4. General recursion operator Cayley–Hamilton / Chebyshev recurrence $R_g^2 - 2 c_1 R_g + (c_1^2 - c_2)\mathbbm 1 = 0$ (`eq: Rg quadratic`) and generating Hamiltonian inverse $\mathcal G(\nu_1,\dots,\nu_4)$ (`eq: G4`).
