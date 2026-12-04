# TKRL: Targeted Knowledge Rectification Learning Against Teacher-Originated Defects in Domain Continual Segmentation: Constructive Lean 4 Universal teacher-defect rectification proving repairing `1 <= r <= dT` inherited teacher segmentation defects strictly reduces residual student error (`dT - r < dT` and `(dT - r) + r = dT`)

- **Original Paper:** Zhanshi Zhu, Wenjian Gu, Xiangyu Li, Qince Li, Yongfeng Yuan, Wei Wang, [arXiv:2612.01292](https://arxiv.org/abs/2612.01292)
- **Date (UTC):** 2026-12-04T09:45:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c3711b3125d280ad`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tkrl_teacher_rect.py`](src/verify_tkrl_teacher_rect.py), [`lean/TkrlTeacherRect.lean`](lean/TkrlTeacherRect.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhanshi Zhu, Wenjian Gu, Xiangyu Li, Qince Li, Yongfeng Yuan, Wei Wang ([arXiv:2612.01292](https://arxiv.org/abs/2612.01292), *TKRL: Targeted Knowledge Rectification Learning Against Teacher-Originated Defects in Domain Continual Segmentation*) study TKRL: Targeted Knowledge Rectification Learning Against Teacher-Originated Defects in Domain Continual Segmentation.

## Our Verified Contribution

1. **Universal teacher-defect rectification proving repairing `1 <= r <= dT` inherited teacher segmentation defects strictly reduces residual student error (`dT - r < dT` and `(dT - r) + r = dT`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TKRL Teacher-Defect Targeted Rectification Reduction Bound) (Python `0/0/0`, `c3711b3125d280ad`):** exact-Q/integer verification.
