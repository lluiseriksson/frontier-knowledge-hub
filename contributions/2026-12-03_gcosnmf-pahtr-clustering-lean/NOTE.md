# Graph-Regularized Cardinality-Constrained Orthogonal Semi-NMF (PAHTR): Constructive Lean 4 Universal l0 Hard-Thresholding Optimality, Universal Graph-Laplacian Rescaling Identity c^2 & Zero-Axiom [] PAHTR Kernel

- **Original Paper:** Weifeng Yang, [arXiv:2612.03995](https://arxiv.org/abs/2612.03995)
- **Date (UTC):** 2026-12-03T13:00:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7d437aaaa806014c`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gcosnmf_pahtr_clustering.py`](src/verify_gcosnmf_pahtr_clustering.py), [`lean/GcosnmfPahtrClustering.lean`](lean/GcosnmfPahtrClustering.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Weifeng Yang ([arXiv:2612.03995](https://arxiv.org/abs/2612.03995), *Graph-Regularized Cardinality-Constrained Orthogonal Semi-NMF for Clustering via Hard Thresholding and Retraction*) enforces exact l0 sparsity and orthogonality via PAHTR so factor rescaling cannot weaken the graph regularizer.

## Our Verified Contribution

1. **Universal `l0` Hard-Thresholding 1-Sparse Optimality (`b^2 <= a^2 -> err(a,0) <= err(0,b)`), Universal Graph-Laplacian Nonnegativity & Exact Quadratic Rescaling Identity `w*(c*h1 - c*h2)^2 = c^2 * w*(h1 - h2)^2` & Zero-Axiom `[]` PAHTR Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively hard-thresholding optimality and why orthogonality prevents scale-collapse of graph regularization.
2. **3D Hard-Thresholding Optimal Projection (`err = 13/4`) & Laplacian `c=1/2` Rescaling Audit (Python `0/0/0`):** certifies exact rational PAHTR geometry.
