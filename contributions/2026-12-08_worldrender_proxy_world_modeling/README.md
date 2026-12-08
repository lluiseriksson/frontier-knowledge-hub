# Cycle #2021 — WorldRender Memory Support Algebra & Depth-Visibility Tolerance (`arXiv:2612.11702`)

- **Paper:** Chaofan Luo, Zihao Yang, Wangbo Yu, Wenbo Hu, Xiao-Lei Li, Yiran Wang, Zhihang Zhong, Shaofeng Zhang, Ying Shan, Yanyong Zhang, *WorldRender: A Multi-Modal and Multi-Fidelity Dataset for Proxy-Conditioned World Modeling*, [`arXiv:2612.11702`](https://arxiv.org/abs/2612.11702) (`cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_worldrender_proxy_world_modeling.py`](./verify_worldrender_proxy_world_modeling.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/WorldrenderProxyWorldModeling.lean`](./lean/WorldrenderProxyWorldModeling.lean)

## Verified Core Results
1. **Revisit Memory Support Set Algebra (`eq:memory-support`):** Verifies persistence region $\mathcal{S} = (\mathcal{F}(t_H) \cap \mathcal{F}(t_R)) \setminus \bigcup_{t\in[t_H+\delta, t_R-\delta]} \mathcal{F}(t)$ containment, interval non-emptiness $t_R - t_H \ge 2\delta$, and temporal complement partition over finite voxel footprints.
2. **Depth-Visibility Tolerance Band (`eq:supp-training-visibility`) & DINO Feature Alignment (`eq:dino-score`):** Exact rational checks of $|z_h - d_h| \le \frac{15}{100} + \frac{3}{100} d_h$ ($100|z_h - d_h| \le 15 + 3 d_h$), triangle stability, and unit-normalized cosine similarity $|f_H^\top f_R| \le 1$.
