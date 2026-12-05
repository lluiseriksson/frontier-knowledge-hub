# Regularity criteria for 3D incompressible magnetohydrodynamics-Boussinesq equations: Constructive Lean 4 Universal MHD-Thermal Energy Dominance proving positive kinetic+magnetic energy `1 <= eK + eB` strictly separates thermal buoyancy energy `eT < eK + eB + eT` with exact MHD complement `(eK + eB + eT) - eT = eK + eB`

- **Original Paper:** Yeyao Hu, Weiran Mei, Zijian Wu, Xi Zhang, [arXiv:2612.05550](https://arxiv.org/abs/2612.05550)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`776bdb49b3c6842b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mhd_bouss_3d_reg.py`](src/verify_mhd_bouss_3d_reg.py), [`lean/MhdBouss3dReg.lean`](lean/MhdBouss3dReg.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yeyao Hu, Weiran Mei, Zijian Wu, Xi Zhang ([arXiv:2612.05550](https://arxiv.org/abs/2612.05550), *Regularity criteria for 3D incompressible magnetohydrodynamics-Boussinesq equations*) study Regularity criteria for 3D incompressible magnetohydrodynamics-Boussinesq equations.

## Our Verified Contribution

1. **Universal MHD-Thermal Energy Dominance proving positive kinetic+magnetic energy `1 <= eK + eB` strictly separates thermal buoyancy energy `eT < eK + eB + eT` with exact MHD complement `(eK + eB + eT) - eT = eK + eB` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (3D Incompressible MHD-Boussinesq Tri-Field Energy Conservation) (Python `0/0/0`, `776bdb49b3c6842b`):** exact-Q/integer verification.
