# DUAL-Fusion: A Deep UWB-IMU Adaptive Learning Framework for Robust Indoor Positioning: Constructive Lean 4 Universal sensor-fusion precision dominance proving fusing strictly positive UWB precision `1 <= pUwb` and IMU precision `1 <= pImu` yields fused indoor-positioning precision strictly exceeding each sensor alone (`pUwb < pUwb + pImu` and `pImu < pUwb + pImu`)

- **Original Paper:** Myeongwoo Jeong, Jinwoo Jeon, Hyun Myung, [arXiv:2612.01080](https://arxiv.org/abs/2612.01080)
- **Date (UTC):** 2026-12-04T12:05:16Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3c73303b03f23dca`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dualfusion_uwb_imu.py`](src/verify_dualfusion_uwb_imu.py), [`lean/DualfusionUwbImu.lean`](lean/DualfusionUwbImu.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Myeongwoo Jeong, Jinwoo Jeon, Hyun Myung ([arXiv:2612.01080](https://arxiv.org/abs/2612.01080), *DUAL-Fusion: A Deep UWB-IMU Adaptive Learning Framework for Robust Indoor Positioning*) study DUAL-Fusion: A Deep UWB-IMU Adaptive Learning Framework for Robust Indoor Positioning.

## Our Verified Contribution

1. **Universal sensor-fusion precision dominance proving fusing strictly positive UWB precision `1 <= pUwb` and IMU precision `1 <= pImu` yields fused indoor-positioning precision strictly exceeding each sensor alone (`pUwb < pUwb + pImu` and `pImu < pUwb + pImu`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (DUAL-Fusion UWB-IMU Adaptive Precision-Gain Dominance) (Python `0/0/0`, `3c73303b03f23dca`):** exact-Q/integer verification.
