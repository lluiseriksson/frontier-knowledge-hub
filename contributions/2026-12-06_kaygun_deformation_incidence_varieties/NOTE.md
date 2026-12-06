# Atabey Kaygun (arXiv:2511.17169) — Geometry of Deformations via Incidence Varieties

- **Source:** [arXiv:2511.17169](https://arxiv.org/abs/2511.17169) (`moduli-space.tex`)
- **Author:** Atabey Kaygun (Istanbul Technical University)
- **Domain:** Deformation Theory, Hochschild-Harrison-Leibniz Cohomology & Moduli Spaces

## Core Results

1. **GL-Equivariant Incidence Variety Realization (Sections 1–3):**
   In $V^{2,1} = \mathrm{Hom}(V \otimes V, V)$ ($\dim V = n$), Kaygun constructs $\mathrm{GL}(V)$-equivariant bilinear incidence varieties $\mathrm{As}(V) \subset V^{2,1} \times V^{2,1}$ whose diagonal slice ($x = y$) recovers $\mathrm{Alg}(V)$ (cut out by $n^4$ quadrics) and $\mathrm{Comm}(V)$, while an analogous symmetrized incidence locus yields $\mathrm{Leib}(V)$ ($n^4$ quadrics) and $\mathrm{Lie}(V)$.
2. **Fibers Equal 2-Cocycle Spaces:**
   For any algebra law $x$, the incidence fiber $F_x$ is canonically isomorphic to $Z^2(V_x, V_x)$ (Hochschild for associative, Harrison symmetric for commutative, Leibniz for right Leibniz, and Chevalley–Eilenberg for Lie), recovering tangent spaces and GIT orbit/stack tangents geometrically.
3. **Open Rigid Strata via Invariant Trace / Killing Forms (`thm:Aguiar`, `thm:rigidity-moduli`, `thm:Killing-Leibniz`, `thm:rigid-ULie`):**
   Using the principal trace discriminant $\Delta(x)$ (Aguiar) on $\mathrm{Alg}(V)$ / étale discriminant on $\mathrm{Comm}(V)$ and the Ayupov–Omirov Killing form $\kappa_R$ on $\mathrm{Leib}(V)$ / $\mathrm{Lie}(V)$, Kaygun proves that separable, finite étale, and semisimple Lie strata decompose into open rigid $\mathrm{GL}(V)$-orbits where $HH^2 = \mathrm{Harr}^2 = H^2_{\mathrm{CE}} = 0$, whereas generic Leibniz algebras remain singular.

## Verification Summary

- `verify_kaygun_deformation_incidence_varieties.py`: Exact rational (`Fraction`) computations verifying the $n^4$ associative and Leibniz quadratic equations on explicit $n=2, 3$ algebras ($\mathbb{Q} \times \mathbb{Q}$, $\mathbb{Q}[t]/(t^2)$, $\mathfrak{sl}_2(\mathbb{Q})$), exact isomorphism $\ker(\delta_{\mathrm{HH}}^2) = Z^2$ and $\ker(\delta_{\mathrm{CE}}^2) = Z^2_{\mathrm{CE}}$ with $H^2_{\mathrm{CE}}(\mathfrak{sl}_2, \mathfrak{sl}_2) = 0$ ($\dim Z^2 = \dim B^2 = 3$) vs nonzero $H^2_{\mathrm{HH}}(\mathbb{Q}[t]/(t^2))$, and non-degeneracy ($\Delta \neq 0$) of principal trace forms on separable algebras vs $\Delta = 0$ on dual numbers.
- `KaygunDeformationIncidenceVarieties.lean`: 20 Lean 4.36.0 theorems formalizing bilinear multiplication space dimension $n^3$, quadratic equation counts $n^4$, symmetric Harrison degree bounds, and Whitehead rigidity orbit-tangent equalities (zero bad axioms, zero `omega`).
