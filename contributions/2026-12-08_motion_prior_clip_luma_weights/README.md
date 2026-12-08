# Cycle #2188 — Visual Trajectory Motion Weights & Rec.601 Luminance Conservation (`arXiv:2612.11311`)

- **Paper:** Jingxi Zhang, Lei Wang, Yongsheng Gao, Jun Zhou, *Motion Prior Conditioning for Visual Trajectory Forecasting*, [`arXiv:2612.11311`](https://arxiv.org/abs/2612.11311) (`cs.CV`, `cs.AI`, `cs.LG`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_motion_prior_clip_luma_weights.py`](./verify_motion_prior_clip_luma_weights.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/MotionPriorClipLumaWeights.lean`](./lean/MotionPriorClipLumaWeights.lean)

## Verified Core Results
1. **Rec.601 Exact Rational Luma Normalization (`G_t`):** Exact rational checks on $0.299 R + 0.587 G + 0.114 B = \frac{299 R + 587 G + 114 B}{1000}$ proving exact simplex preservation $299 + 587 + 114 = 1000$ and invariant uniform-gray response $G_t(c, c, c) = c$.
2. **Clipped Confidence Weights & Displacement Mask (`eq:motion_weight`):** Exact verification of $\alpha_{t,i} = \mathrm{clip}(\|\Delta p_{t,i}\|_2 / \tau_m, 0, 1) \in [0, 1]$ and reliability mass $R_t \in [0, 1]$ invariance bounds.
