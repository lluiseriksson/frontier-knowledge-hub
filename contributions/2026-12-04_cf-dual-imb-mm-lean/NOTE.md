# Breaking the Feedback Loop: Counterfactual Dual Reallocation for Multimodal Imbalanced Learning: Constructive Lean 4 Universal Budget-Preserving Imbalance Contraction proving transferring `d >= 1` gradient weight (`w2 + 2 * d <= w1`) from dominant modality `w1` to suppressed modality `w2` strictly preserves total budget `(w1 - d) + (w2 + d) = w1 + w2` and shrinks modality gap `(w1 - d) - (w2 + d) < w1 - w2`

- **Original Paper:** Siqi Lu, Yongbin Zheng, Jianhang Yao, Wanying Xu, Jiansong Yang, Yanhong Sheng, Shengjian Bai, [arXiv:2612.05437](https://arxiv.org/abs/2612.05437)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c7303c0b5120d00f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cf_dual_imb_mm.py`](src/verify_cf_dual_imb_mm.py), [`lean/CfDualImbMm.lean`](lean/CfDualImbMm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Siqi Lu, Yongbin Zheng, Jianhang Yao, Wanying Xu, Jiansong Yang, Yanhong Sheng, Shengjian Bai ([arXiv:2612.05437](https://arxiv.org/abs/2612.05437), *Breaking the Feedback Loop: Counterfactual Dual Reallocation for Multimodal Imbalanced Learning*) study Breaking the Feedback Loop: Counterfactual Dual Reallocation for Multimodal Imbalanced Learning.

## Our Verified Contribution

1. **Universal Budget-Preserving Imbalance Contraction proving transferring `d >= 1` gradient weight (`w2 + 2 * d <= w1`) from dominant modality `w1` to suppressed modality `w2` strictly preserves total budget `(w1 - d) + (w2 + d) = w1 + w2` and shrinks modality gap `(w1 - d) - (w2 + d) < w1 - w2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Counterfactual Dual Reallocation Multimodal Imbalance-Gap Contraction) (Python `0/0/0`, `c7303c0b5120d00f`):** exact-Q/integer verification.
