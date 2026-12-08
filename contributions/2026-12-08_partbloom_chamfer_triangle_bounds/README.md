# Cycle #2056 — PartBloom Symmetric 3D Part-Assembly Chamfer Metric (`arXiv:2612.11570`)

- **Paper:** Yuanbo Lyu, Zhiheng Li, Saining Zhang, Junhao Chen, Hao Zhao, *PartBloom: Structure First, Detail Blooms*, [`arXiv:2612.11570`](https://arxiv.org/abs/2612.11570) (`cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_partbloom_chamfer_triangle_bounds.py`](./verify_partbloom_chamfer_triangle_bounds.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/PartbloomChamferTriangleBounds.lean`](./lean/PartbloomChamferTriangleBounds.lean)

## Verified Core Results
1. **Symmetric Sum Chamfer Metric (`X_suppl.tex`):** Exact rational verification of $\mathrm{CD}(P, Q) = \frac{1}{|P|}\sum_{p \in P} \min_{q \in Q} \|p-q\|_1 + \frac{1}{|Q|}\sum_{q \in Q} \min_{p \in P} \|q-p\|_1$ (and squared Euclidean analogue), confirming strict non-negativity, self-coincidence vanishing $\mathrm{CD}(P, P) = 0$, exchange symmetry $\mathrm{CD}(P, Q) = \mathrm{CD}(Q, P)$, and rigid shift invariance.
2. **Part-wise Sub-Cloud Upper Bounds:** Exact checks bounding multi-part assembly errors by the sum/max over structured bounding-box partitions.
