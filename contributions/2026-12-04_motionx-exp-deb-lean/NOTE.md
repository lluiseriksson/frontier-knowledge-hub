# MotionX: Motion Deblurring through Exposure Decomposition: Constructive Lean 4 Universal Sub-Exposure Motion-Blur Reduction proving splitting exposure into `kSub >= 2` sharp slices of duration `dt >= 1` strictly shortens per-slice integration `dt < kSub * dt`

- **Original Paper:** Yu Liang, Yueqian Lin, Lixun Zhang, Lichen Zhu, Hai Helen Li, Yiran Chen, [arXiv:2612.00266](https://arxiv.org/abs/2612.00266)
- **Date (UTC):** 2026-12-04T12:06:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9e979c3939c9768d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_motionx_exp_deb.py`](src/verify_motionx_exp_deb.py), [`lean/MotionxExpDeb.lean`](lean/MotionxExpDeb.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yu Liang, Yueqian Lin, Lixun Zhang, Lichen Zhu, Hai Helen Li, Yiran Chen ([arXiv:2612.00266](https://arxiv.org/abs/2612.00266), *MotionX: Motion Deblurring through Exposure Decomposition*) study MotionX: Motion Deblurring through Exposure Decomposition.

## Our Verified Contribution

1. **Universal Sub-Exposure Motion-Blur Reduction proving splitting exposure into `kSub >= 2` sharp slices of duration `dt >= 1` strictly shortens per-slice integration `dt < kSub * dt` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MotionX Sub-Exposure Temporal Decomposition Bound) (Python `0/0/0`, `9e979c3939c9768d`):** exact-Q/integer verification.
