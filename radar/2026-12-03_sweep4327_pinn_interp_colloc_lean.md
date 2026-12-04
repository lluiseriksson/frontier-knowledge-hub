# Sweep #4327 — A Learnable Interpolant Flow Sampling Method for Physics-Informed Neural Networks: Constructive Lean 4 Universal collocation-budget conservation proving shifting `d <= nBnd` adaptive collocation points from boundary to high-residual PDE interior preserves total sample budget (`(nInt + d) + (nBnd - d) = nInt + nBnd`) (`arXiv:2612.00900`)

- **Date (UTC):** 2026-12-04T12:05:35Z
- **Original author(s):** Congying Chang, Shilun Wei, Kejun Tang, Zhengan Yao, Zhihong Xia ([arXiv:2612.00900](https://arxiv.org/abs/2612.00900))
- **Contribution:** `contributions/2026-12-04_pinn-interp-colloc-lean` (#4224)
- **Verification:** Python `0/0/0` (`35df4259244ab4b2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal collocation-budget conservation proving shifting `d <= nBnd` adaptive collocation points from boundary to high-residual PDE interior preserves total sample budget (`(nInt + d) + (nBnd - d) = nInt + nBnd`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (PINN Interpolant-Flow Interior-vs-Boundary Collocation Conservation) (`0/0/0`):** exact arithmetic audit (`35df4259244ab4b2`).
