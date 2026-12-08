# Cycle #2146 — VLX-Decide Chance-Adjusted Scoring & Uniform MADI Blend (`arXiv:2612.11416`)

- **Paper:** Tiancheng Zhao, Peng Liu, Yibo Ma, Chunxin Fang, Kyusong Lee, *VLX-Decide: A System One Model for Multimodal Agents across Digital and Physical Environments*, [`arXiv:2612.11416`](https://arxiv.org/abs/2612.11416) (`cs.CL`, `cs.AI`, `cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_vlx_decide_madi_weighted_score.py`](./verify_vlx_decide_madi_weighted_score.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/VlxDecideMadiWeightedScore.lean`](./lean/VlxDecideMadiWeightedScore.lean)

## Verified Core Results
1. **Chance-Adjusted Score Normalization (`5_exp_setup.tex`):** Exact rational checks on $s_b = \min\left(1, \max\left(0, \frac{a_b - c_b}{1 - c_b}\right)\right) \in [0, 1]$, verifying $s_b = 0$ at or below chance $a_b \le c_b$ and $s_b = 1$ at perfect accuracy $a_b = 1$.
2. **Equal-Weight Seven-Domain MADI Collapse (`eq:madi_capability`, `eq:madi`):** Exact algebraic identity $\mathrm{MADI} = \frac{6\,\mathrm{MADI}_6 + 100 S_{\mathrm{general}}}{7} = \frac{100}{7}\left(\sum_{d=1}^6 S_d + S_{\mathrm{general}}\right) \in [0, 100]$.
