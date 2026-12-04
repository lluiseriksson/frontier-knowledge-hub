# CoKIO: Command-Conditioned Kinematic-Inertial Odometry with Visual Fusion for Quadruped Robots: Constructive Lean 4 Universal Harmonic Precision-Fusion Bound proving that for positive inverse-variance precisions `pKI >= 1` and `pVis >= 1`, fused precision `pKI + pVis` strictly dominates both sensor channels `pKI < pKI + pVis ∧ pVis < pKI + pVis`

- **Original Paper:** Yang Ren, Nianjin Ye, Haipeng Li, Bo Yang, Hai Jiang, Menglong Yang, Wei Li, Lanpeng Jia, Ping Tan, [arXiv:2612.04854](https://arxiv.org/abs/2612.04854)
- **Date (UTC):** 2026-12-04T18:59:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2e0c35963dd1633d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cokio_quad_odom.py`](src/verify_cokio_quad_odom.py), [`lean/CokioQuadOdom.lean`](lean/CokioQuadOdom.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yang Ren, Nianjin Ye, Haipeng Li, Bo Yang, Hai Jiang, Menglong Yang, Wei Li, Lanpeng Jia, Ping Tan ([arXiv:2612.04854](https://arxiv.org/abs/2612.04854), *CoKIO: Command-Conditioned Kinematic-Inertial Odometry with Visual Fusion for Quadruped Robots*) study CoKIO: Command-Conditioned Kinematic-Inertial Odometry with Visual Fusion for Quadruped Robots.

## Our Verified Contribution

1. **Universal Harmonic Precision-Fusion Bound proving that for positive inverse-variance precisions `pKI >= 1` and `pVis >= 1`, fused precision `pKI + pVis` strictly dominates both sensor channels `pKI < pKI + pVis ∧ pVis < pKI + pVis` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CoKIO Command-Conditioned Kinematic-Inertial-Visual Odometry Fusion Bound) (Python `0/0/0`, `2e0c35963dd1633d`):** exact-Q/integer verification.
