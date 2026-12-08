# Cycle #2033 — LoopViM Gather–Broadcast Attention & Row-Stochastic Contraction (`arXiv:2612.11715`)

- **Paper:** Xingyu Chen, Yue Chen, Huachen Gao, Baorui Ma, Andreas Geiger, Anpei Chen, *LoopViM: Looped Visual Memory Transformer*, [`arXiv:2612.11715`](https://arxiv.org/abs/2612.11715) (`cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_loopvim_visual_memory_attention.py`](./verify_loopvim_visual_memory_attention.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/LoopvimVisualMemoryAttention.lean`](./lean/LoopvimVisualMemoryAttention.lean)

## Verified Core Results
1. **Gather–Broadcast Row-Stochastic Closure (`eq:supp-gather`, `eq:supp-broadcast`):** Exact rational checks verifying that composing row-stochastic gather attention $\alpha_r^h \in \mathbb{R}^{L\times N}$ ($\sum_j \alpha_{ij}=1$) with row-stochastic broadcast attention $\beta_r^h \in \mathbb{R}^{N\times L}$ yields a row-stochastic Markov operator $M = \beta_r^h \alpha_r^h \in \mathbb{R}^{N\times N}$ ($\sum_k M_{ik} = 1$, $M_{ik} \ge 0$).
2. **Convex-Hull Value Enclosure & Multi-Head Concatenation Dimension Conservation (`eq:head-concatenation`, `eq:transformer-branches`):** Exact checks that $B_r^h = \beta_r^h \alpha_r^h V_X^h$ remains bounded within $[\min V_X^h, \max V_X^h]$ componentwise, shrinking L_inf oscillation diameter across looped recurrent passes.
