# Nested Effective Resistance Partitions & Eulerian Sparsification: Constructive Lean 4 Universal Edge-Laplacian PSD Identity, Eulerian 3-Cycle Symmetrization & Zero-Axiom [] Foster Trace Kernel

- **Original Paper:** Richard Peng, Sushant Sachdeva, Paul Zhang, Yibin Zhao, [arXiv:2612.03239](https://arxiv.org/abs/2612.03239)
- **Date (UTC):** 2026-12-03T10:29:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ba9929769378d91a`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_effective_resistance_eulerian_sparsification.py`](src/verify_effective_resistance_eulerian_sparsification.py), [`lean/EffectiveResistanceEulerianSparsification.lean`](lean/EffectiveResistanceEulerianSparsification.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Richard Peng, Sushant Sachdeva, Paul Zhang, and Yibin Zhao ([arXiv:2612.03239](https://arxiv.org/abs/2612.03239), *Nested Effective Resistance Partitions and Eulerian Sparsification*) construct nested effective-resistance graph partitions for near-linear-time Eulerian Laplacian sparsification.

## Our Verified Contribution

1. **Universal Edge-Laplacian Quadratic Form PSD Identity, Universal Eulerian 3-Cycle Symmetrized-Laplacian PSD Identity & Zero-Axiom `[]` Foster Trace Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively `u*w*(u-v) + v*w*(v-u) = w*(u-v)^2 >= 0` for all `w >= 0`, proves `2*x^T L_dir x = sum (x_i - x_{i+1})^2` on directed 3-cycles, and certifies exact Foster trace `= n - 1` on `K_3` and diamond `K_4 - e` with zero axioms.
2. **Weighted Diamond-Graph Exact Grounded-Laplacian Foster Theorem & Eulerian Digraph Symmetrization Audit (Python `0/0/0`):** certifies `sum w_e R_eff(e) = 3 = n - 1`, leverage scores in `(0, 1]`, and exact Eulerian row/column zero balance.
