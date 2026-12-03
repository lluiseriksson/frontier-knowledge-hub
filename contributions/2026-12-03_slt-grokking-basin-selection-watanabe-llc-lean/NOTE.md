# Basin-Selection Perspective on Grokking via Singular Learning Theory: Constructive Lean 4 Universal Watanabe Free-Energy LLC Ordering, Rank-1 Singular Locus & Zero-Axiom [] Crossover Kernel

- **Original Paper:** Ben Cullen, Sergio Estan-Ruiz, Riya Danait & Jiayi Li, [arXiv:2603.01192](https://arxiv.org/abs/2603.01192)
- **Date (UTC):** 2026-12-03T08:16:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`84548d29247ab827`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_slt_grokking_basin_selection.py`](src/verify_slt_grokking_basin_selection.py), [`lean/SLTGrokkingBasinSelection.lean`](lean/SLTGrokkingBasinSelection.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ben Cullen, Sergio Estan-Ruiz, Riya Danait, and Jiayi Li ([arXiv:2603.01192](https://arxiv.org/abs/2603.01192), *A Basin-Selection Perspective on Grokking via Singular Learning Theory*) analyze grokking in quadratic networks through Watanabe's Singular Learning Theory (SLT), showing that competing near-zero-loss basins are ranked by their Local Learning Coefficient (LLC) while training transitions from higher-LLC memorizing basins to lower-LLC generalizing basins.

## Our Verified Contribution

1. **Universal Watanabe Free-Energy LLC Basin-Selection Law, Universal Quadratic-Network Rank-1 Singular Locus `det(u v^T) = 0` & Zero-Axiom `[]` Crossover/Parseval Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that any strictly lower-LLC basin (`lamGen < lamMem`) strictly minimizes Watanabe free energy at zero loss and wins with excess training loss `n*dL` iff `n*dL < (lamMem - lamGen)*logN`, proves `det(u v^T) = 0` identically for rank-1 quadratic weights, and certifies the exact finite-sample crossover plus `Z_5` Parseval variance identity with zero axioms.
2. **Exact Rational SLT Basin-Crossover, Scale-Gauge Symmetry `(c*u, v/c)` & `Z_5` Parseval Audit (Python `0/0/0`):** verifies exact rational free-energy ordering (`lam_gen = 3/2 < lam_mem = 2`), crossover inversion between `n=100` and `n=10000`, and continuous gauge degeneracy lowering the LLC.
