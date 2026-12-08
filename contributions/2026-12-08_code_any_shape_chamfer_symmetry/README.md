# Cycle #2032 — Code Any Shape Bidirectional Chamfer Metric & 3D Program Symmetry (`arXiv:2612.11712`)

- **Paper:** Zehan Zheng, Wei Cao, Chenlong Wang, Xingrui Wang, Esther Xu Fei, Jianwen Xie, Yaoyao Liu, Jieneng Chen, Alan Yuille, *Code Any Shape: Feedforward 3D Program Generation from a Single Image*, [`arXiv:2612.11712`](https://arxiv.org/abs/2612.11712) (`cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_code_any_shape_chamfer_symmetry.py`](./verify_code_any_shape_chamfer_symmetry.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/CodeAnyShapeChamferSymmetry.lean`](./lean/CodeAnyShapeChamferSymmetry.lean)

## Verified Core Results
1. **Bidirectional Chamfer Distance Axioms (`eq:suppl_cd`):** Exact rational verification of $d(Q, Q^\star) = \tfrac{1}{2}\!\left(\frac{1}{|Q|}\sum_{x\in Q} \delta(x, T^\star) + \frac{1}{|Q^\star|}\sum_{y\in Q^\star} \delta(y, T)\right)$ on finite 3D point clouds: strict non-negativity $d \ge 0$, coincidence vanishing $d(Q, Q) = 0$, and exact exchange symmetry $d(Q, Q^\star) = d(Q^\star, Q)$.
2. **One-Sided Precision / Completeness Decomposition:** Verifies $d(Q, Q^\star) \ge \frac{1}{2}\max(\mathrm{Acc}(Q \to T^\star), \mathrm{Comp}(Q^\star \to T))$ and Euclidean squared-distance reflection symmetry.
