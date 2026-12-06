# Hisham Sati & Urs Schreiber (arXiv:2511.12720) — Orientations of Orbi-K-Theory Measuring Topological Phases and Brane Charges

- **Source:** [arXiv:2511.12720](https://arxiv.org/abs/2511.12720) (`main.tex` & `Introduction.tex`)
- **Authors:** Hisham Sati, Urs Schreiber (CQTS, NYU Abu Dhabi)
- **Domain:** Equivariant Homotopy Theory, Orbi-K-Theory & Topological Phases

## Core Results

1. **Unstable Nonabelian Classification vs Stable Orientation (`OverviewChargesInCohomology`):**
   Microscopic "fragile" topological Chern phases on gapped nodal lines in the 2D Brillouin torus and M-brane probe charges in 11D spacetime are classified by unstable (orbi) Cohomotopy ($\pi^2$, $\pi^4$), which factor through the complex Hopf fibration $S^1 \to S^3 \to S^2$ ($\mathbb{C}P^1$) and quaternionic Hopf fibration $S^3 \to S^7 \to S^4$ ($\mathbb{H}P^1$). Measuring these fragile classes in stable cohomology corresponds precisely to furnishing universal complex/quaternionic orientations in dimensions $4$ and $10$.
2. **Cohesive Orbi-Orientifold K-Theory Model:**
   Constructs $\mathrm{U}(2)/\mathrm{Sp}(2)$-equivariant $4$- and $10$-dimensional $\mathbb{C}$/$\mathbb{H}$-orientations in twisted orbifold $K$-theory within cohesive homotopy theory, interpreted via an extraordinary character map from Cohomotopy-twisted Cohomotopy to relative orbi-$K$-theory.
3. **Applications (`FragilePhasesAndMicroscopicCharges`):**
   Refines the classification of 2-band crystalline topological insulators sensitive to nodal-line gapping history and quantifies M-string charges inside M5-brane worldvolumes.

## Verification Summary

- `verify_sati_schreiber_orientations_orbi_k_theory.py`: Exact integer division-algebra checks verifying the complex Brahmagupta–Fibonacci $2$-square norm identity and quaternionic Euler $4$-square norm identity ($|q_1 q_2|^2 = |q_1|^2 |q_2|^2$), Hopf map projection to $S^2 \subset \mathbb{R}^3$ and $S^4 \subset \mathbb{R}^5$, exact rational Euler/Pontryagin classes on $\mathbb{C}P^n$ and $\mathbb{H}P^n$, and unstable-to-stable cohomotopical degree dimensions ($2, 3, 4, 7, 10, 11$).
- `SatiSchreiberOrientationsOrbiKTheory.lean`: 20 Lean 4.36.0 theorems formalizing complex/quaternionic Hopf sphere fiber dimensions, 4D/10D orientation degree bounds, division algebra dimensions ($1, 2, 4, 8$), and Bott $2$-periodicity congruences (zero bad axioms, zero `omega`).
