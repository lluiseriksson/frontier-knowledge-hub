# DistillCast: On-Policy Preference Optimization via Self-Distillation for Precipitation Nowcasting: Constructive Lean 4 Universal CSI Numerator-Denominator Monotonicity proving that holding storm hits `h` fixed while shrinking misses `m' <= m` and false alarms `fa' <= fa` strictly or monotonically shrinks the CSI denominator `h + m' + fa' <= h + m + fa` while keeping `h <= h + m' + fa'`

- **Original Paper:** Kaiyi Xu, Junchao Gong, Wenxiao Zhao, Haobo Li, Fenghua Ling, Ben Fei, [arXiv:2612.05292](https://arxiv.org/abs/2612.05292)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8d64dabeeb91c1d9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_distillcast_now.py`](src/verify_distillcast_now.py), [`lean/DistillcastNow.lean`](lean/DistillcastNow.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kaiyi Xu, Junchao Gong, Wenxiao Zhao, Haobo Li, Fenghua Ling, Ben Fei ([arXiv:2612.05292](https://arxiv.org/abs/2612.05292), *DistillCast: On-Policy Preference Optimization via Self-Distillation for Precipitation Nowcasting*) study DistillCast: On-Policy Preference Optimization via Self-Distillation for Precipitation Nowcasting.

## Our Verified Contribution

1. **Universal CSI Numerator-Denominator Monotonicity proving that holding storm hits `h` fixed while shrinking misses `m' <= m` and false alarms `fa' <= fa` strictly or monotonically shrinks the CSI denominator `h + m' + fa' <= h + m + fa` while keeping `h <= h + m' + fa'` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DistillCast Precipitation Nowcasting Critical-Success-Index Monotonicity Bound) (Python `0/0/0`, `8d64dabeeb91c1d9`):** exact-Q/integer verification.
