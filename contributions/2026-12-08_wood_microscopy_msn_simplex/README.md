# Cycle #2184 — Wood Microscopy Masked Siamese Prototype Pooling & Balanced Accuracy (`arXiv:2612.11327`)

- **Paper:** Ryuji Yamaguchi, Miyuki Matsuo-Ueda, Suyako Tazuru, Shuoye Chen, *Pretrained Vision Transformers for Wood Microscopy via Masked Siamese Networks*, [`arXiv:2612.11327`](https://arxiv.org/abs/2612.11327) (`cs.LG`, `cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_wood_microscopy_msn_simplex.py`](./verify_wood_microscopy_msn_simplex.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/WoodMicroscopyMsnSimplex.lean`](./lean/WoodMicroscopyMsnSimplex.lean)

## Verified Core Results
1. **Batch-View Prototype Simplex Averaging (`p_bar`):** Exact rational checks confirming $\bar p = \frac{1}{BV} \sum_{i=1}^B \sum_{v=1}^V p_{iv}$ lies strictly on the $K$-simplex whenever every view-anchor prediction $p_{iv} \in \Delta^K$, achieving exact minimum entropy regularizer penalty on uniform collapse $\bar p_j = 1/K$.
2. **Macro-Balanced Species Accuracy (`eq:xd`):** Exact checks on $B.\mathrm{Acc.} \in [0, 1]$ per-species recall normalization independent of species imbalance ratios.
