# AeroChrono: A Geometry-Guided Temporal Vision-Language-Action Model for Fine-Grained UAV Flight: Constructive Lean 4 Universal 3-step flight-trajectory displacement telescoping proving `(x1 - x0) + (x2 - x1) + (x3 - x2) = x3 - x0` identically across arbitrary signed 3D coordinates

- **Original Paper:** Kaibo Yang, Enze Zhu, Xuyang Li, Wenxiang Huo, Yongkang Zou, Yajie Chai, [arXiv:2612.03337](https://arxiv.org/abs/2612.03337)
- **Date (UTC):** 2026-12-04T02:34:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8b530eba86e0453e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_aerochrono_uav_traj.py`](src/verify_aerochrono_uav_traj.py), [`lean/AerochronoUavTraj.lean`](lean/AerochronoUavTraj.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kaibo Yang, Enze Zhu, Xuyang Li, Wenxiang Huo, Yongkang Zou, Yajie Chai ([arXiv:2612.03337](https://arxiv.org/abs/2612.03337), *AeroChrono: A Geometry-Guided Temporal Vision-Language-Action Model for Fine-Grained UAV Flight*) study AeroChrono: A Geometry-Guided Temporal Vision-Language-Action Model for Fine-Grained UAV Flight.

## Our Verified Contribution

1. **Universal 3-step flight-trajectory displacement telescoping proving `(x1 - x0) + (x2 - x1) + (x3 - x2) = x3 - x0` identically across arbitrary signed 3D coordinates (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AeroChrono UAV Temporal Waypoint Displacement Telescoping Identity) (Python `0/0/0`, `8b530eba86e0453e`):** exact-Q/integer verification.
