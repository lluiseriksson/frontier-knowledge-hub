# Cycle #2179 — FineRich GRPO Advantage Zero-Sum & OPSD Objective (`arXiv:2612.11339`)

- **Paper:** Beibei Zhang, Zongyi Li, Jun Lan, Zhiheng Li, Huijia Zhu, Weiqiang Wang, *FineRich: Towards Holistic Fine-grained Text-rich Image Understanding via Versatile HTML-based Synthesis*, [`arXiv:2612.11339`](https://arxiv.org/abs/2612.11339) (`cs.CV`).
- **Verification scripts:**
  - Zero-float exact rational verifier: [`verify_finerich_grpo_prefix_calibration.py`](./verify_finerich_grpo_prefix_calibration.py)
  - Constructive `Init`-only Lean 4.36.0 module (20 theorems, Init-only, ALL_ZERO_BAD): [`lean/FinerichGrpoPrefixCalibration.lean`](./lean/FinerichGrpoPrefixCalibration.lean)

## Verified Core Results
1. **Group-Relative Advantage Zero-Sum Normalization (`eq:grpo-objective`):** Exact rational checks confirming $A_i = \frac{R_i - \bar R}{\sigma_R + \epsilon}$ satisfies $\sum_{i=1}^G A_i = 0$ identically and collapses to $A_i = 0$ on uniform group rewards.
2. **Sparse-Prefix OPSD Loss Bound (`eq:sparse-objective`):** Exact checks on weighted sparse KL + prefix supervision loss $\mathcal{L}_{\mathrm{OPSD}} = \frac{1}{N}\sum_{t \in \mathcal{S}} w_t D_{\mathrm{KL}} + \lambda \mathcal{L}_{\mathrm{prefix}} \ge \lambda \mathcal{L}_{\mathrm{prefix}}$.
