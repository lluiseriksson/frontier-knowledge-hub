# Cycle #2086 — Agricultural Pinhole Mapping & Temporal Max-Score Fusion (`arXiv:2612.11650`)

- **Paper:** Travimadox Webb, Paul Amayo, Talifhani Nemaangani, *From Words to Rows: Prompt-Conditioned Real-Time Semantic Mapping for Agricultural Robots*, [`arXiv:2612.11650`](https://arxiv.org/abs/2612.11650) (`cs.RO`, `cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_agri_semantic_mapping_max_fusion.py`](./verify_agri_semantic_mapping_max_fusion.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/AgriSemanticMappingMaxFusion.lean`](./lean/AgriSemanticMappingMaxFusion.lean)

## Verified Core Results
1. **3D Agricultural Pinhole Reprojection & Depth Consistency (`main.tex`):** Exact rational verification of `(X, Y, Z) = ((u-c_x)D/f, D, (v-c_z)D/f)`, principal-point centering `(c_x, c_z) -> (0, D, 0)`, and depth MAE nonnegativity.
2. **Temporal Max Confidence Fusion (`eq:temporal_max`):** Exact verification that `m_t = max(m_{t-1}, a_t)` is monotonically non-decreasing (`m_t >= m_{t-1}`) and permutation-invariant over sequential frame updates.
