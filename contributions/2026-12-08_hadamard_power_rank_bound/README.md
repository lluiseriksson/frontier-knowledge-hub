# Cycle #2185 — Hadamard Product & Elementwise Power Rank Bounds (`arXiv:2612.11315`)

- **Paper:** Qiushi Huang et al., *Post-training LLMs could have parameter updates with power-law decayed spectra under Hadamard division*, [`arXiv:2612.11315`](https://arxiv.org/abs/2612.11315) (`cs.LG`, `cs.AI`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_hadamard_power_rank_bound.py`](./verify_hadamard_power_rank_bound.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/HadamardPowerRankBound.lean`](./lean/HadamardPowerRankBound.lean)

## Verified Core Results
1. **Hadamard Product & Symmetric Power Rank (`theorem_Hadamard_product_rank`, `theorem_Hadamard_power_rank`):** Exact rational Gaussian-elimination rank checks verifying $\operatorname{rank}(C \odot D) \le \operatorname{rank}(C)\operatorname{rank}(D)$ and $\operatorname{rank}(C^{[k]}) \le \binom{\operatorname{rank}(C) + k - 1}{k}$ for $k \in \{2, 3\}$.
2. **Hadamard Weight Update Factorization (`eq:post_pre_relationship`):** Exact verification of $\Delta W = W_{\mathrm{post}} - W_{\mathrm{pre}} = W_{\mathrm{pre}}^{[k]} \odot M_k$ zero-pattern preservation and power-law bounding.
