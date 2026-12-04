# Lightweight No-Reference Video Quality Assessment for Consumer Devices With Dual Heterogeneously Pre-Trained CNNs and Trainable-Range Control: Constructive Lean 4 Universal range-clamping soundness proving `clamp(lo, hi, y)` lies inside `[lo, hi]` for ALL raw predictions `y : Int` (when `lo <= hi`) and leaves in-range predictions identically unchanged

- **Original Paper:** Sungman Hong, Yujeong Sim, Jinsoo Jeong, Sojung Lee, [arXiv:2612.03138](https://arxiv.org/abs/2612.03138)
- **Date (UTC):** 2026-12-04T02:34:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e75239f3fb8007bd`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_nrvqa_range_clamp.py`](src/verify_nrvqa_range_clamp.py), [`lean/NrvqaRangeClamp.lean`](lean/NrvqaRangeClamp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sungman Hong, Yujeong Sim, Jinsoo Jeong, Sojung Lee ([arXiv:2612.03138](https://arxiv.org/abs/2612.03138), *Lightweight No-Reference Video Quality Assessment for Consumer Devices With Dual Heterogeneously Pre-Trained CNNs and Trainable-Range Control*) study Lightweight No-Reference Video Quality Assessment for Consumer Devices With Dual Heterogeneously Pre-Trained CNNs and Trainable-Range Control.

## Our Verified Contribution

1. **Universal range-clamping soundness proving `clamp(lo, hi, y)` lies inside `[lo, hi]` for ALL raw predictions `y : Int` (when `lo <= hi`) and leaves in-range predictions identically unchanged (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Lightweight NR-VQA Trainable-Range Control Clamping Soundness) (Python `0/0/0`, `e75239f3fb8007bd`):** exact-Q/integer verification.
