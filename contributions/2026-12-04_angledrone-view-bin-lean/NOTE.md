# AngleDrone: Benchmarking Full-Range Viewpoint Robustness in UAV Optical Object Detection: Constructive Lean 4 Universal angular-viewpoint binning proving indexing any discrete azimuth angle `a` into `1 <= B` uniform circular sectors via `a % B` stays strictly in bounds (`a % B < B`)

- **Original Paper:** Xianping Ma, Yukun Li, Kunlin Wu, Shan Su, Chao Peng, Xiaokang Zhang, [arXiv:2612.01321](https://arxiv.org/abs/2612.01321)
- **Date (UTC):** 2026-12-04T09:45:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`29df1223275637d4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_angledrone_view_bin.py`](src/verify_angledrone_view_bin.py), [`lean/AngledroneViewBin.lean`](lean/AngledroneViewBin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xianping Ma, Yukun Li, Kunlin Wu, Shan Su, Chao Peng, Xiaokang Zhang ([arXiv:2612.01321](https://arxiv.org/abs/2612.01321), *AngleDrone: Benchmarking Full-Range Viewpoint Robustness in UAV Optical Object Detection*) study AngleDrone: Benchmarking Full-Range Viewpoint Robustness in UAV Optical Object Detection.

## Our Verified Contribution

1. **Universal angular-viewpoint binning proving indexing any discrete azimuth angle `a` into `1 <= B` uniform circular sectors via `a % B` stays strictly in bounds (`a % B < B`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AngleDrone Full-Range UAV Viewpoint Angular-Bin Divisibility) (Python `0/0/0`, `29df1223275637d4`):** exact-Q/integer verification.
