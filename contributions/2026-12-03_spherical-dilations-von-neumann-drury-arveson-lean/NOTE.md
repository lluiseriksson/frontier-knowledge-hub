# Spherical Dilations & von Neumann's Inequality for Multi-Variable Weighted Shifts: Constructive Lean 4 Universal Spherical Lagrange-von Neumann Bound, Drury-Arveson Weight Conservation & Zero-Axiom [] Row-Isometry Kernel

- **Original Paper:** Surjit Kumar, Milan Kumar Mal, [arXiv:2612.04151](https://arxiv.org/abs/2612.04151)
- **Date (UTC):** 2026-12-03T10:29:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f61499c71fa949d5`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_spherical_dilations_von_neumann.py`](src/verify_spherical_dilations_von_neumann.py), [`lean/SphericalDilationsVonNeumann.lean`](lean/SphericalDilationsVonNeumann.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Surjit Kumar and Milan Kumar Mal ([arXiv:2612.04151](https://arxiv.org/abs/2612.04151), *Spherical Dilations and von Neumann's Inequality for Multi-variable Weighted Shifts*) study spherical dilations and multivariable von Neumann inequalities for commuting weighted shift tuples.

## Our Verified Contribution

1. **Universal 2-Variable Spherical Lagrange-von Neumann Bound, Universal Drury-Arveson 3-Shift Weight Conservation & Zero-Axiom `[]` Pythagorean Spherical Row-Isometry Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively `(c1^2+c2^2)(z1^2+z2^2) - (c1 z1 + c2 z2)^2 = (c1 z2 - c2 z1)^2 >= 0`, proves Drury-Arveson 3-shift forward-weight conservation, and certifies rational spherical row-isometries with zero axioms.
2. **215-Multi-Index Drury-Arveson 3-Shift Coisometry, Multinomial Kernel (`n=0..4`) & 75-Pair Spherical von Neumann Audit (Python `0/0/0`):** verifies exact adjoint row-coisometry `sum alpha_j / |alpha| = 1`.
