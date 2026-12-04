# What Limits Thermal Infrared Object Detection? A Controlled Study across Five Benchmarks: Constructive Lean 4 Universal variance-significance dominance proving when a thermal detector exceeds baseline by training-variance band `sBase + v <= sNew` with `1 <= v`, improvement strictly clears zero (`sBase < sNew`) and leaves `v <= sNew - sBase`

- **Original Paper:** Guoqing Zhu, Chao Tian, Chao Yang, Honghu Pan, Qiang Wang, Zhenyu He, [arXiv:2612.03070](https://arxiv.org/abs/2612.03070)
- **Date (UTC):** 2026-12-04T04:51:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fa4a3fbe2af25f98`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tir_det_5bench.py`](src/verify_tir_det_5bench.py), [`lean/TirDet5bench.lean`](lean/TirDet5bench.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Guoqing Zhu, Chao Tian, Chao Yang, Honghu Pan, Qiang Wang, Zhenyu He ([arXiv:2612.03070](https://arxiv.org/abs/2612.03070), *What Limits Thermal Infrared Object Detection? A Controlled Study across Five Benchmarks*) study What Limits Thermal Infrared Object Detection? A Controlled Study across Five Benchmarks.

## Our Verified Contribution

1. **Universal variance-significance dominance proving when a thermal detector exceeds baseline by training-variance band `sBase + v <= sNew` with `1 <= v`, improvement strictly clears zero (`sBase < sNew`) and leaves `v <= sNew - sBase` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Thermal-IR Five-Benchmark Variance-Exceeding Improvement Margin) (Python `0/0/0`, `fa4a3fbe2af25f98`):** exact-Q/integer verification.
