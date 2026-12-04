# Beyond Missing Information: Contamination Control and Cross-State Calibration for Missing-Modality RGB-IR Object Detection: Constructive Lean 4 Universal tri-state modality partition proving paired RGB-IR, RGB-only, and IR-only frames satisfy associative summation and exact single-modality remainder (`(nBoth + nRgb) + nIr = nBoth + (nRgb + nIr)`)

- **Original Paper:** Siqi Jiang, Xianhui Liu, Lingyun Hu, [arXiv:2612.01770](https://arxiv.org/abs/2612.01770)
- **Date (UTC):** 2026-12-04T09:44:49Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`97988600cdeebd12`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rgbir_missing_calib.py`](src/verify_rgbir_missing_calib.py), [`lean/RgbirMissingCalib.lean`](lean/RgbirMissingCalib.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Siqi Jiang, Xianhui Liu, Lingyun Hu ([arXiv:2612.01770](https://arxiv.org/abs/2612.01770), *Beyond Missing Information: Contamination Control and Cross-State Calibration for Missing-Modality RGB-IR Object Detection*) study Beyond Missing Information: Contamination Control and Cross-State Calibration for Missing-Modality RGB-IR Object Detection.

## Our Verified Contribution

1. **Universal tri-state modality partition proving paired RGB-IR, RGB-only, and IR-only frames satisfy associative summation and exact single-modality remainder (`(nBoth + nRgb) + nIr = nBoth + (nRgb + nIr)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Missing-Modality RGB-IR Cross-State Partition Conservation) (Python `0/0/0`, `97988600cdeebd12`):** exact-Q/integer verification.
