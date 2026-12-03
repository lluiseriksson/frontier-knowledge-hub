# Spatially Adaptive Sparse-Grid Combination Technique: Constructive Lean 4 Universal 2D Boolean-Sum Exactness on Additive Functions, Universal Tensor-Product Bilinear Remainder Identity & Zero-Axiom [] Kernel

- **Original Paper:** Cesare Bracco, Carlotta Giannelli, Sofia Imperatore, Ernesto Palchetti, Lorenzo Tamellini, [arXiv:2612.03448](https://arxiv.org/abs/2612.03448)
- **Date (UTC):** 2026-12-03T14:18:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cc20f3097f2cfb08`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_sparse_grid_combination.py`](src/verify_sparse_grid_combination.py), [`lean/SparseGridCombination.lean`](lean/SparseGridCombination.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Cesare Bracco, Carlotta Giannelli, Sofia Imperatore, Ernesto Palchetti, and Lorenzo Tamellini ([arXiv:2612.03448](https://arxiv.org/abs/2612.03448), *Spatially adaptive sparse-grid approximation via a combination technique of HB-spline least-squares*) combine hierarchical B-spline adaptive refinement with sparse-grid Boolean combination operators.

## Our Verified Contribution

1. **Universal 2D Sparse-Grid Boolean Combination Exactness (`(g x + h y0) + (g x0 + h y) - (g x0 + h y0) = g x + h y`), Universal Bilinear-Product Remainder Identity (`g x*h y - C(g*h) = (g x - g x0)*(h y - h y0)`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact additive reproduction and mixed-difference error factorization.
2. **Exact-Q Bivariate Quadratic-Additive Combination Audit (Python `0/0/0`):** confirms exact zero error.
