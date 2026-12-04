# Sweep #4939 — CoKIO: Command-Conditioned Kinematic-Inertial Odometry with Visual Fusion for Quadruped Robots: Constructive Lean 4 Universal Harmonic Precision-Fusion Bound proving that for positive inverse-variance precisions `pKI >= 1` and `pVis >= 1`, fused precision `pKI + pVis` strictly dominates both sensor channels `pKI < pKI + pVis ∧ pVis < pKI + pVis` (`arXiv:2612.04854`)

- **Date (UTC):** 2026-12-04T18:59:24Z
- **Original author(s):** Yang Ren, Nianjin Ye, Haipeng Li, Bo Yang, Hai Jiang, Menglong Yang, Wei Li, Lanpeng Jia, Ping Tan ([arXiv:2612.04854](https://arxiv.org/abs/2612.04854))
- **Contribution:** `contributions/2026-12-04_cokio-quad-odom-lean` (#4793)
- **Verification:** Python `0/0/0` (`2e0c35963dd1633d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Harmonic Precision-Fusion Bound proving that for positive inverse-variance precisions `pKI >= 1` and `pVis >= 1`, fused precision `pKI + pVis` strictly dominates both sensor channels `pKI < pKI + pVis ∧ pVis < pKI + pVis` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CoKIO Command-Conditioned Kinematic-Inertial-Visual Odometry Fusion Bound) (`0/0/0`):** exact arithmetic audit (`2e0c35963dd1633d`).
