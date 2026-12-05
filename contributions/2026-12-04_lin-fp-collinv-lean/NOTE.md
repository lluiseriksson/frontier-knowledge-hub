# Exact collision-invariant reduction and semi-analytical propagation of the full linearized Fokker-Planck operator: Constructive Lean 4 Universal Nullspace Quotient Dimension proving quotienting out `nInv < dFull` exact collision invariants (density, momentum, energy) yields strictly smaller propagating subspace `dFull - nInv < dFull` with `(dFull - nInv) + nInv = dFull`.

- **Original Paper:** Jian Wang, Lei Ye, Yefeng Yu, Yang Chen, [arXiv:2612.04933](https://arxiv.org/abs/2612.04933)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6b91a5d8c4bb332b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lin_fp_collinv.py`](src/verify_lin_fp_collinv.py), [`lean/LinFpCollinv.lean`](lean/LinFpCollinv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jian Wang, Lei Ye, Yefeng Yu, Yang Chen ([arXiv:2612.04933](https://arxiv.org/abs/2612.04933), *Exact collision-invariant reduction and semi-analytical propagation of the full linearized Fokker-Planck operator*) study Exact collision-invariant reduction and semi-analytical propagation of the full linearized Fokker-Planck operator.

## Our Verified Contribution

1. **Universal Nullspace Quotient Dimension proving quotienting out `nInv < dFull` exact collision invariants (density, momentum, energy) yields strictly smaller propagating subspace `dFull - nInv < dFull` with `(dFull - nInv) + nInv = dFull`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Linearized Fokker-Planck Exact Collision-Invariant Subspace Reduction) (Python `0/0/0`, `6b91a5d8c4bb332b`):** exact-Q/integer verification.
