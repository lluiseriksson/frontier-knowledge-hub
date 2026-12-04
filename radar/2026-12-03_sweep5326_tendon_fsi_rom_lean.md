# Sweep #5326 — A Residual-Stabilized Reduced-Order Newtonian FSI Framework for Underwater Tendon-Driven Continuum Robots: Constructive Lean 4 Universal ROM Dense-Linear-Solve Speedup proving reducing FSI degrees of freedom `dRom < dFsi` strictly shrinks both quadratic matrix-vector cost `dRom * dRom < dFsi * dFsi` and cubic Newton-solve cost `dRom * dRom * dRom < dFsi * dFsi * dFsi` (`arXiv:2612.05400`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Zhenye Luo, Siyi Ma, Fangju Yang, Yuhao Wang, Cesare Stefanini, Ke Wu ([arXiv:2612.05400](https://arxiv.org/abs/2612.05400))
- **Contribution:** `contributions/2026-12-04_tendon-fsi-rom-lean` (#5162)
- **Verification:** Python `0/0/0` (`69b1c7e08e3ed058`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal ROM Dense-Linear-Solve Speedup proving reducing FSI degrees of freedom `dRom < dFsi` strictly shrinks both quadratic matrix-vector cost `dRom * dRom < dFsi * dFsi` and cubic Newton-solve cost `dRom * dRom * dRom < dFsi * dFsi * dFsi` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Underwater Continuum-Robot Reduced-Order FSI Cubic-Solver Speedup Bound) (`0/0/0`):** exact arithmetic audit (`69b1c7e08e3ed058`).
