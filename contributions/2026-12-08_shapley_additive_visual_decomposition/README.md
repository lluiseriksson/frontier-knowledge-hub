# Cycle #2114 — Shapley Additive Decomposition for 3DQA Branches (`arXiv:2612.11495`)

- **Paper:** Haodi Weng, Jingyao Zheng, Lik-Hang Lee, *Decomposing Language Priors and Visual Contributions in 3DQA: Where Do Answers Come From?*, [`arXiv:2612.11495`](https://arxiv.org/abs/2612.11495) (`cs.CV`, `cs.CL`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_shapley_additive_visual_decomposition.py`](./verify_shapley_additive_visual_decomposition.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/ShapleyAdditiveVisualDecomposition.lean`](./lean/ShapleyAdditiveVisualDecomposition.lean)

## Verified Core Results
1. **Additive Game Shapley Identity (`thm:shapley_additive`):** Exact rational/combinatorial checks over $2^n$ subsets ($n = 2, 3, 4$) confirming $\sum_{s=0}^{n-1} \binom{n-1}{s} \frac{s!(n-1-s)!}{n!} = 1$ and $\phi_j(v) = c_j$ when $v(S) = \sum_{k \in S} c_k$.
2. **Four-Branch Logit Efficiency & Decomposition (`eq:zf`):** Exact verification that $\mathbf{z}_f = \mathbf{z}_{\text{lang}} + \mathbf{z}_{U_P} + \mathbf{z}_{U_I} + \mathbf{z}_{S}$ preserves coalition efficiency $\sum_{j} \phi_j(v) = v(N)$ cleanly.
