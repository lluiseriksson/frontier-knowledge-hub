# Symmetry-Enforced Uniqueness of the Ideal Chern Band in the Kagome Lattice: Constructive Lean 4 Exact lambda_SO^2 = 1/3 Spin-1 Uniqueness, Universal QGT Trace-Determinant Ideal Bound & Zero-Axiom [] Gamma-Spectrum Kernel

- **Original Paper:** Manato Fujimoto, [arXiv:2612.01510](https://arxiv.org/abs/2612.01510)
- **Date (UTC):** 2026-12-03T07:03:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6be56d2530634ee9`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_kagome_ideal_chern_uniqueness.py`](src/verify_kagome_ideal_chern_uniqueness.py), [`lean/KagomeIdealChernUniqueness.lean`](lean/KagomeIdealChernUniqueness.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Manato Fujimoto ([arXiv:2612.01510](https://arxiv.org/abs/2612.01510), *Symmetry-enforced uniqueness of the ideal Chern band in the kagome lattice*) proves that `C_3` rotation and inversion symmetry select a unique `C = 1` ideal Chern band on the kagome lattice, realized by spin-1 tight-binding Hamiltonians with nearest-neighbor spin-orbit coupling `lambda_SO = 1/sqrt(3)`.

## Our Verified Contribution

1. **Universal `3*lambda_SO^2 = 1` Spin-1 Uniqueness, QGT Trace-Determinant Ideal-Band Bound & Zero-Axiom `[]` `{-4, 0, +4}` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) exact kagome `Gamma`-point determinant uniqueness `det(H(0)) = 16*(q - 3*p) = 0 <-> 3*p = q` (`lambda_SO^2 = 1/3`), at which the characteristic polynomial factors identically as `E^3 - 16*E = E*(E - 4)*(E + 4)` (exact spin-1 spectrum!); (b) universal 2x2 Hermitian QGT trace-determinant bound `(g_xx + g_yy)^2 >= Omega^2` with exact ideal-band saturation iff `g_xx = g_yy, g_xy = 0, det(Q) = 0`; and (c) **ZERO-AXIOM `[]`** exact root & ideal-QGT kernel.
2. **Exact `Q(sqrt(3), i)` 3x3 Kagome Eigenvector & QGT Ideal-Band Audit (Python `0/0/0`):** Verifies all 3 exact eigenvectors of `H(0)` over `Q(sqrt(3), i)` with eigenvalues `{+4, 0, -4}` and 4 exact QGT trace-bound cases.
