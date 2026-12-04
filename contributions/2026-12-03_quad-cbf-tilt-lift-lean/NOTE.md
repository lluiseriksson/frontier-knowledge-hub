# Recovery-Aware Energy-Limiting Control Barrier Functions for Input-Constrained Quadrotors: Constructive Lean 4 Universal thrust-saturation tradeoff proving that under total actuator cap `t_lat + t_vert <= t_max`, increasing urgent lateral braking `t_lat1 <= t_lat2 <= t_max` strictly reduces available vertical lift headroom (`t_max - t_lat2 <= t_max - t_lat1`)

- **Original Paper:** WangYang Liu, Shuling Wang, [arXiv:2612.00945](https://arxiv.org/abs/2612.00945)
- **Date (UTC):** 2026-12-04T04:50:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3bf37584839d9315`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_quad_cbf_tilt_lift.py`](src/verify_quad_cbf_tilt_lift.py), [`lean/QuadCbfTiltLift.lean`](lean/QuadCbfTiltLift.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

WangYang Liu, Shuling Wang ([arXiv:2612.00945](https://arxiv.org/abs/2612.00945), *Recovery-Aware Energy-Limiting Control Barrier Functions for Input-Constrained Quadrotors*) study Recovery-Aware Energy-Limiting Control Barrier Functions for Input-Constrained Quadrotors.

## Our Verified Contribution

1. **Universal thrust-saturation tradeoff proving that under total actuator cap `t_lat + t_vert <= t_max`, increasing urgent lateral braking `t_lat1 <= t_lat2 <= t_max` strictly reduces available vertical lift headroom (`t_max - t_lat2 <= t_max - t_lat1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Input-Constrained Quadrotor CBF Lateral-Braking vs Vertical-Lift Margin Bound) (Python `0/0/0`, `3bf37584839d9315`):** exact-Q/integer verification.
