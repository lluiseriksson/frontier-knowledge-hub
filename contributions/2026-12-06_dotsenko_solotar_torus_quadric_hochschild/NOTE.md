# Vladimir Dotsenko & Andrea Solotar (arXiv:2511.18073) — Algebraic Versions of T^2 and P^1 x P^1 and Hochschild Cohomology

- **Source:** [arXiv:2511.18073](https://arxiv.org/abs/2511.18073) (`CupProducts08-12.tex`)
- **Authors:** Vladimir Dotsenko (IRMA, Strasbourg), Andrea Solotar (IMAS-CONICET / UBA & GTIIT)
- **Domain:** Hochschild Cohomology, Exceptional Collections & Noncommutative Algebra

## Core Results

1. **Counterexamples to Triangular Cup-Product Vanishing (Sections 1–3):**
   Bustamante's conjecture (proved by Artenstein–Letz–Oswald–Solotar) guarantees that positive-degree cup products vanish in the Hochschild cohomology $HH^\bullet(\Lambda, \Lambda)$ of *monomial* triangular algebras. Dotsenko and Solotar show this fails for general triangular quadratic Koszul algebras of global dimension $2$ arising from geometry and topology:
   - **Incidence Algebras of Posets Realizing $\mathbb{T}^2$ (Section 2):** By Gerstenhaber–Schack, $HH^\bullet(I(P), I(P)) \cong H^\bullet(\mathbb{T}^2) \cong H^\bullet(S^1)^{\otimes 2}$ as Gerstenhaber algebras, giving non-zero degree-$(1,1) \to 2$ cup products on explicit 7-vertex and subdivision posets realizing the torus.
   - **Exceptional Collections on $\mathbb{P}^1 \times \mathbb{P}^1$ (Section 3):** Including the tensor square $K_2 \otimes K_2$ of the Kronecker quiver path algebra.
2. **Deformation Behavior and Derived Equivalence Divergence (Sections 4–5):**
   Deformations can preserve total Hochschild cohomology dimension while extinguishing positive-degree cup products, and derived-equivalent triangular algebras for $\mathbb{P}^1 \times \mathbb{P}^1$ exhibit starkly different deformation cohomology profiles from Belmans' computation.

## Verification Summary

- `verify_dotsenko_solotar_torus_quadric_hochschild.py`: Exact integer/rational (`Fraction`) verification on the minimal 7-vertex Möbius/Boardman simplicial torus $\mathbb{T}^2_s$ (`V=7, E=21, F=14, \chi=0`): computes boundary matrices $\partial_1, \partial_2$, verifies $\partial_1 \partial_2 = 0$, proves $\beta_0 = 1, \beta_1 = 2, \beta_2 = 1$, constructs explicit independent $1$-cocycles $\alpha, \beta \in Z^1$ and proves their simplicial cup product $\langle \alpha \smile \beta, [\mathbb{T}^2_s] \rangle \neq 0$, alongside Kronecker tensor algebra $K_2^{\otimes 2}$ dimension checks.
- `DotsenkoSolotarTorusQuadricHochschild.lean`: 20 Lean 4.36.0 theorems formalizing the minimal torus Euler identity $7 + 14 = 21$, Betti numbers $1 - 2 + 1 = 0$, Kronecker quiver dimension products, and triangular quiver acyclicity degree bounds (zero bad axioms, zero `omega`).
