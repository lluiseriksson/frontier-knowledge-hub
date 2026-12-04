# Quadrotor External-Wrench Estimation via Physically Structured Residual Learning: Constructive Lean 4 Universal sensorless external-wrench identifiability proving that subtracting exact structured aerodynamic residual `w_aero` from total measured wrench `w_aero + w_ext` recovers `w_ext` with zero absorption error, and any residual mismatch `e` biases the estimate by `-e`

- **Original Paper:** Xuanang Lei, Yufei Jin, Shuyang Shi, Fangcheng Zhu, Yunfan Ren, [arXiv:2612.03394](https://arxiv.org/abs/2612.03394)
- **Date (UTC):** 2026-12-04T02:34:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9b3fb5c0fc95e852`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_quad_wrench_resid.py`](src/verify_quad_wrench_resid.py), [`lean/QuadWrenchResid.lean`](lean/QuadWrenchResid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xuanang Lei, Yufei Jin, Shuyang Shi, Fangcheng Zhu, Yunfan Ren ([arXiv:2612.03394](https://arxiv.org/abs/2612.03394), *Quadrotor External-Wrench Estimation via Physically Structured Residual Learning*) study Quadrotor External-Wrench Estimation via Physically Structured Residual Learning.

## Our Verified Contribution

1. **Universal sensorless external-wrench identifiability proving that subtracting exact structured aerodynamic residual `w_aero` from total measured wrench `w_aero + w_ext` recovers `w_ext` with zero absorption error, and any residual mismatch `e` biases the estimate by `-e` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quadrotor Physically Structured External-Wrench Exact Separation) (Python `0/0/0`, `9b3fb5c0fc95e852`):** exact-Q/integer verification.
