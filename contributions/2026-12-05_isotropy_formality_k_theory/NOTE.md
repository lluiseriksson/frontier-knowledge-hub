# Equivariant Formality and Representation Theory (arXiv:2609.00448)

- **Author:** Chi-Kwong Fok (Xi'an Jiaotong-Liverpool University)
- **Core Results:**
  - **Torsion-Free-Free Regularity Criterion (`Theorem rep`):** For any compact connected Lie group `G` and connected Lie subgroup `K`, `(G, K)` is isotropy formal iff `R := i^* R(G; Q)` is regular at `I := i^* I(G; Q)` inside `R(K; Q)` (removing the assumption that `pi_1(G)` is torsion-free). As a corollary, `R(PSU(3); Q)` IS regular at its augmentation ideal, correcting Hodgkin's claim.
  - **Self-Dual Circle & Corank-1 Invariant Polynomial Criteria (`Theorems circle, invtpoly, corank1`):** Shows `(G, S)` for a circle subgroup `S` is isotropy formal iff every `G`-representation restricts to a self-dual `S`-representation, and classifies all corank-1 isotropy formal pairs `(G, S)` for compact connected simple `G` via `Phi_L not in (f_1, ..., f_n)^2` (`F_4, E_6, E_7, E_8` have no formal corank-1 torus subgroups).
  - **Equivariant `K`-Theoretic Index Pairing (`Theorem indexthry`):** Characterizes isotropy formality of `(G, S)` by non-degeneracy of the pairing `pi_*(a * b) not in I(S; Q)` with `b in Lambda^{rk G - rk S}_{R(S; Q)} L_S`.
- **Verification:** `verify_isotropy_formality_k_theory.py` + `IsotropyFormalityKTheory.lean` (20 theorems, 0 bad axioms, Lean 4.36.0).