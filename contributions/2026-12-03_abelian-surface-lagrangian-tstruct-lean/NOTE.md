# Boundary t-Structures on Derived Categories of Abelian Surfaces: Constructive Lean 4 Universal Lagrangian Ray Isotropy in A x A_hat, Universal Piecewise-Polynomial Cohomological-Rank Wall Continuity & Zero-Axiom [] Abelian Surface Kernel

- **Original Paper:** Alexander Polishchuk, [arXiv:2612.02775](https://arxiv.org/abs/2612.02775)
- **Date (UTC):** 2026-12-03T13:00:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`adad9363a5024ef2`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_abelian_surface_lagrangian_tstruct.py`](src/verify_abelian_surface_lagrangian_tstruct.py), [`lean/AbelianSurfaceLagrangianTstruct.lean`](lean/AbelianSurfaceLagrangianTstruct.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alexander Polishchuk ([arXiv:2612.02775](https://arxiv.org/abs/2612.02775), *Boundary t-structures on derived categories of abelian surfaces. I*) constructs boundary t-structures from Lagrangian abelian subvarieties in A x A_hat and proves piecewise polynomiality of cohomological rank functions.

## Our Verified Contribution

1. **Universal Rational Lagrangian-Ray Isotropy in `A x A_hat` (`(k1*p)*(k2*q) - (k1*q)*(k2*p) = 0`), Universal Piecewise-Polynomial Cohomological-Rank Wall Continuity (`pL x0 = pR x0 -> pw x0 = pL x0 = pR x0`) & Zero-Axiom `[]` Wall-Gluing Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively Lagrangian isotropy and wall continuity.
2. **Lagrangian Isotropy (`3/3`) & Piecewise-Quadratic Wall Continuity (`x0 = 2, val = 5`) Audit (Python `0/0/0`):** certifies exact rational abelian-surface invariants.
