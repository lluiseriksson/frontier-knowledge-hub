# When Vision Falters: Vision-Language-Action Control for Indoor UAVs: Constructive Lean 4 Universal flight-horizon error monotonicity proving bounding per-step degraded-vision tracking error (`eRob <= eBase`) guarantees cumulative trajectory deviation `H * eRob <= H * eBase` over any `H`-step indoor flight

- **Original Paper:** Zhouyi Zheng, Yaoyang Xu, Hongde Shen, Xin Ge, Bi Yuanjie, Yong-Sheng Huang, [arXiv:2612.03092](https://arxiv.org/abs/2612.03092)
- **Date (UTC):** 2026-12-04T04:51:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9fcab705f7e42529`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_indoor_uav_vla.py`](src/verify_indoor_uav_vla.py), [`lean/IndoorUavVla.lean`](lean/IndoorUavVla.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhouyi Zheng, Yaoyang Xu, Hongde Shen, Xin Ge, Bi Yuanjie, Yong-Sheng Huang ([arXiv:2612.03092](https://arxiv.org/abs/2612.03092), *When Vision Falters: Vision-Language-Action Control for Indoor UAVs*) study When Vision Falters: Vision-Language-Action Control for Indoor UAVs.

## Our Verified Contribution

1. **Universal flight-horizon error monotonicity proving bounding per-step degraded-vision tracking error (`eRob <= eBase`) guarantees cumulative trajectory deviation `H * eRob <= H * eBase` over any `H`-step indoor flight (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Indoor-UAV Degraded-Vision VLA Cumulative Trajectory Error Bound) (Python `0/0/0`, `9fcab705f7e42529`):** exact-Q/integer verification.
