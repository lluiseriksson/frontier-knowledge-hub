# Cycle #2065 — Water Model Kish Effective Sample Fraction & Tetrahedral Potential Bounds (`arXiv:2612.11592`)

- **Paper:** Alexander Zhao, Achuth Chandrasekhar, Dariush M. Heiranian, Amir Barati Farimani, *LLM agents refine a single-site water model*, [`arXiv:2612.11592`](https://arxiv.org/abs/2612.11592) (`cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_water_model_kish_effective_sample.py`](./verify_water_model_kish_effective_sample.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/WaterModelKishEffectiveSample.lean`](./lean/WaterModelKishEffectiveSample.lean)

## Verified Core Results
1. **Kish Effective Sample Ratio (`si.tex`):** Exact Cauchy-Schwarz verification of `f = (sum w_k)^2 / (N sum w_k^2) in [1/N, 1]` over Boltzmann reweighting ratios `w_k > 0`, proving `f = 1` iff all weights agree and exact uniform lower bound `1/N`.
2. **Short-Range Clamped Repulsion & Coordination Gate (`eq:U`):** Exact checks on truncated coordination hinge `(1 - n_i/n_*)_+^4 >= 0` vanishing identically whenever `n_i >= n_*`.
