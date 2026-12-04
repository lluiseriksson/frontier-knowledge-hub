# ARM: Aligning Rewards with Metrics for Image Aesthetic Assessment: Constructive Lean 4 Universal reward-metric alignment proving any positively scaled affine calibration (`1 <= a`) preserves strict aesthetic ranking across image pairs (`m1 < m2` implies `a * m1 + b < a * m2 + b`)

- **Original Paper:** Zhaowang Wu, Lin Liao, Boyong Du, Weiwei Duan, Yuxiang Nong, Kaixin Deng, [arXiv:2612.01149](https://arxiv.org/abs/2612.01149)
- **Date (UTC):** 2026-12-04T09:45:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ea9248e9231eb83b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_arm_aesthetic_rank.py`](src/verify_arm_aesthetic_rank.py), [`lean/ArmAestheticRank.lean`](lean/ArmAestheticRank.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhaowang Wu, Lin Liao, Boyong Du, Weiwei Duan, Yuxiang Nong, Kaixin Deng ([arXiv:2612.01149](https://arxiv.org/abs/2612.01149), *ARM: Aligning Rewards with Metrics for Image Aesthetic Assessment*) study ARM: Aligning Rewards with Metrics for Image Aesthetic Assessment.

## Our Verified Contribution

1. **Universal reward-metric alignment proving any positively scaled affine calibration (`1 <= a`) preserves strict aesthetic ranking across image pairs (`m1 < m2` implies `a * m1 + b < a * m2 + b`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (ARM Image-Aesthetic Positive-Affine Reward-Metric Order Preservation) (Python `0/0/0`, `ea9248e9231eb83b`):** exact-Q/integer verification.
