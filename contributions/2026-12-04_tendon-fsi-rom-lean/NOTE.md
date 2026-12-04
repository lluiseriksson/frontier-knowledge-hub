# A Residual-Stabilized Reduced-Order Newtonian FSI Framework for Underwater Tendon-Driven Continuum Robots: Constructive Lean 4 Universal ROM Dense-Linear-Solve Speedup proving reducing FSI degrees of freedom `dRom < dFsi` strictly shrinks both quadratic matrix-vector cost `dRom * dRom < dFsi * dFsi` and cubic Newton-solve cost `dRom * dRom * dRom < dFsi * dFsi * dFsi`

- **Original Paper:** Zhenye Luo, Siyi Ma, Fangju Yang, Yuhao Wang, Cesare Stefanini, Ke Wu, [arXiv:2612.05400](https://arxiv.org/abs/2612.05400)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`69b1c7e08e3ed058`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tendon_fsi_rom.py`](src/verify_tendon_fsi_rom.py), [`lean/TendonFsiRom.lean`](lean/TendonFsiRom.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhenye Luo, Siyi Ma, Fangju Yang, Yuhao Wang, Cesare Stefanini, Ke Wu ([arXiv:2612.05400](https://arxiv.org/abs/2612.05400), *A Residual-Stabilized Reduced-Order Newtonian FSI Framework for Underwater Tendon-Driven Continuum Robots*) study A Residual-Stabilized Reduced-Order Newtonian FSI Framework for Underwater Tendon-Driven Continuum Robots.

## Our Verified Contribution

1. **Universal ROM Dense-Linear-Solve Speedup proving reducing FSI degrees of freedom `dRom < dFsi` strictly shrinks both quadratic matrix-vector cost `dRom * dRom < dFsi * dFsi` and cubic Newton-solve cost `dRom * dRom * dRom < dFsi * dFsi * dFsi` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Underwater Continuum-Robot Reduced-Order FSI Cubic-Solver Speedup Bound) (Python `0/0/0`, `69b1c7e08e3ed058`):** exact-Q/integer verification.
