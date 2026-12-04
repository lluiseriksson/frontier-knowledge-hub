# Sweep #5347 — Breaking the Feedback Loop: Counterfactual Dual Reallocation for Multimodal Imbalanced Learning: Constructive Lean 4 Universal Budget-Preserving Imbalance Contraction proving transferring `d >= 1` gradient weight (`w2 + 2 * d <= w1`) from dominant modality `w1` to suppressed modality `w2` strictly preserves total budget `(w1 - d) + (w2 + d) = w1 + w2` and shrinks modality gap `(w1 - d) - (w2 + d) < w1 - w2` (`arXiv:2612.05437`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Siqi Lu, Yongbin Zheng, Jianhang Yao, Wanying Xu, Jiansong Yang, Yanhong Sheng, Shengjian Bai ([arXiv:2612.05437](https://arxiv.org/abs/2612.05437))
- **Contribution:** `contributions/2026-12-04_cf-dual-imb-mm-lean` (#5183)
- **Verification:** Python `0/0/0` (`c7303c0b5120d00f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Budget-Preserving Imbalance Contraction proving transferring `d >= 1` gradient weight (`w2 + 2 * d <= w1`) from dominant modality `w1` to suppressed modality `w2` strictly preserves total budget `(w1 - d) + (w2 + d) = w1 + w2` and shrinks modality gap `(w1 - d) - (w2 + d) < w1 - w2` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Counterfactual Dual Reallocation Multimodal Imbalance-Gap Contraction) (`0/0/0`):** exact arithmetic audit (`c7303c0b5120d00f`).
