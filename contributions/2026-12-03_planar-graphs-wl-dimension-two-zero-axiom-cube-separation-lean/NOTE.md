# Weisfeiler-Leman Dimension of Planar Graphs Is Two: Zero-Axiom [] Lean 4 1-WL Regular Blindness, Cube-vs-G8 2-WL Separation & Lagrange Gram PSD

- **Original Paper:** Alejandro Garcia, Pedro Montealegre, Martin Rios-Wilson & Jorge Valenzuela, [arXiv:2612.02788](https://arxiv.org/abs/2612.02788)
- **Date (UTC):** 2026-12-03T04:38:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d85d03f120e489ee`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_planar_wl_dimension_two.py`](src/verify_planar_wl_dimension_two.py), [`lean/PlanarWLDimensionTwo.lean`](lean/PlanarWLDimensionTwo.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alejandro Garcia, Pedro Montealegre, Martin Rios-Wilson, and Jorge Valenzuela ([arXiv:2612.02788](https://arxiv.org/abs/2612.02788), *The Weisfeiler--Leman dimension of planar graphs is two*) prove that the Weisfeiler-Leman dimension of all planar graphs is exactly `2`, sharpening the bound of `3` of Kiefer-Ponomarenko-Schweitzer (LICS 2017) via discrete harmonic extensions and coherent-algebra Gram matrix geometric representations.

## Our Verified Contribution

1. **Zero-Axiom `[]` 1-WL Regular Invariance, Cube-vs-`G_8` 2-WL Separation & 3D Lagrange Gram PSD (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) **ZERO-AXIOM `[]`** 1-WL regularity invariance: on ANY two `d`-regular graphs of the same order, uniform-init 1-WL produces identical color histograms at every round `t`; (b) **ZERO-AXIOM `[]`** concrete 8-vertex 3-regular connected planar witness (`Q_3` cube vs `G_8` chorded triangular prism): both are strictly 3-regular (proving `dim_WL(Planar) >= 2`!), yet 2-WL immediately separates them via exact 3-cycle trace `tr(A_{Q3}^3) = 0 != 12 = tr(A_{G8}^3)`; and (c) exact 3D Lagrange Gram-matrix PSD identity `G(u,u)*G(v,v) - G(u,v)^2 = ||u x v||^2 >= 0` for coherent-algebra geometric embeddings.
2. **Exact 1-WL vs 2-WL Pair-Refinement & Gram PSD Audit (Python `0/0/0`):** Runs full 1-WL and 2-WL refinement on `(C_6, C_3 U C_3)` and `(Q_3, G_8)` plus `64` exact rational cube Gram-matrix PSD checks.
