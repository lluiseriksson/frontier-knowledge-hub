# Efficient Post-hoc Calibration in Object Detection without Held-Out Data: Constructive Lean 4 Universal data-retention dominance proving calibrating without carving out a held-out split preserves strictly more training boxes than reserving any non-empty split `1 <= h <= N` (`N - h < N`)

- **Original Paper:** Nikolas Ebert, Didier Stricker, Oliver Wasenmüller, [arXiv:2612.01529](https://arxiv.org/abs/2612.01529)
- **Date (UTC):** 2026-12-04T09:45:07Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`63216a42274d65f8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_posthoc_det_calib.py`](src/verify_posthoc_det_calib.py), [`lean/PosthocDetCalib.lean`](lean/PosthocDetCalib.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nikolas Ebert, Didier Stricker, Oliver Wasenmüller ([arXiv:2612.01529](https://arxiv.org/abs/2612.01529), *Efficient Post-hoc Calibration in Object Detection without Held-Out Data*) study Efficient Post-hoc Calibration in Object Detection without Held-Out Data.

## Our Verified Contribution

1. **Universal data-retention dominance proving calibrating without carving out a held-out split preserves strictly more training boxes than reserving any non-empty split `1 <= h <= N` (`N - h < N`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Zero-Holdout Post-Hoc Object-Detection Calibration Retention) (Python `0/0/0`, `63216a42274d65f8`):** exact-Q/integer verification.
