# Free-Boundary Multi-Fluid Tokamak Equilibria with Toroidal Rotation and Species Separation: Constructive Lean 4 Universal D-T Quasi-Neutrality Conservation proving electron density `nE = nD + nT` balancing deuterium `nD` and heavy tritium `1 <= nT` satisfies `nD < nE` and exact complement `nE - nD = nT`.

- **Original Paper:** Xingyu Li, Huasheng Xie, Lai Wei et al., [arXiv:2611.38335](https://arxiv.org/abs/2611.38335)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ac77d66663228f26`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tok_mfluid_rot.py`](src/verify_tok_mfluid_rot.py), [`lean/TokMfluidRot.lean`](lean/TokMfluidRot.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xingyu Li, Huasheng Xie, Lai Wei et al. ([arXiv:2611.38335](https://arxiv.org/abs/2611.38335), *Free-Boundary Multi-Fluid Tokamak Equilibria with Toroidal Rotation and Species Separation*) study Free-Boundary Multi-Fluid Tokamak Equilibria with Toroidal Rotation and Species Separation.

## Our Verified Contribution

1. **Universal D-T Quasi-Neutrality Conservation proving electron density `nE = nD + nT` balancing deuterium `nD` and heavy tritium `1 <= nT` satisfies `nD < nE` and exact complement `nE - nD = nT`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Multi-Fluid Rotating-Tokamak Quasi-Neutrality Species Conservation) (Python `0/0/0`, `ac77d66663228f26`):** exact-Q/integer verification.
