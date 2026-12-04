# Adding viscosity can destroy stochastic homogenization of quasiconvex Hamilton--Jacobi equations: Constructive Lean 4 Universal viscous-inviscid operator equivalence proving the viscous Hamilton-Jacobi residual `H - nu * L` coincides with the inviscid operator `H` IFF the viscous diffusion term vanishes (`nu * L = 0`)

- **Original Paper:** Guyu Jin, [arXiv:2612.01450](https://arxiv.org/abs/2612.01450)
- **Date (UTC):** 2026-12-04T04:50:39Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f94b18e64bcfba87`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hj_visc_homog_deg.py`](src/verify_hj_visc_homog_deg.py), [`lean/HjViscHomogDeg.lean`](lean/HjViscHomogDeg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Guyu Jin ([arXiv:2612.01450](https://arxiv.org/abs/2612.01450), *Adding viscosity can destroy stochastic homogenization of quasiconvex Hamilton--Jacobi equations*) study Adding viscosity can destroy stochastic homogenization of quasiconvex Hamilton--Jacobi equations.

## Our Verified Contribution

1. **Universal viscous-inviscid operator equivalence proving the viscous Hamilton-Jacobi residual `H - nu * L` coincides with the inviscid operator `H` IFF the viscous diffusion term vanishes (`nu * L = 0`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Quasiconvex Hamilton-Jacobi Viscous Perturbation Recovery Equivalence) (Python `0/0/0`, `f94b18e64bcfba87`):** exact-Q/integer verification.
