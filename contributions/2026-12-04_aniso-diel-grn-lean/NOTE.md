# Electrostatics of homogeneous anisotropic dielectrics: Green's function, metric-adapted multipoles, and consequences for buried charges, surface probes and inclusions: Constructive Lean 4 Universal Anisotropic-Tensor Off-Diagonal Reduction proving diagonalizing a symmetric 3D dielectric tensor (`nTot` entries) to `1 <= nDiag` principal eigenvalues (`nDiag < nTot`) eliminates `nTot - nDiag` cross-terms with `1 ≤ nTot - nDiag`, `nTot - nDiag < nTot`, and `(nTot - nDiag) + nDiag = nTot`.

- **Original Paper:** Joao Elias F. S. Rodrigues, [arXiv:2611.37739](https://arxiv.org/abs/2611.37739)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eb800b8e699baa08`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_aniso_diel_grn.py`](src/verify_aniso_diel_grn.py), [`lean/AnisoDielGrn.lean`](lean/AnisoDielGrn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Joao Elias F. S. Rodrigues ([arXiv:2611.37739](https://arxiv.org/abs/2611.37739), *Electrostatics of homogeneous anisotropic dielectrics: Green's function, metric-adapted multipoles, and consequences for buried charges, surface probes and inclusions*) study Electrostatics of homogeneous anisotropic dielectrics: Green's function, metric-adapted multipoles, and consequences for buried charges, surface probes and inclusions.

## Our Verified Contribution

1. **Universal Anisotropic-Tensor Off-Diagonal Reduction proving diagonalizing a symmetric 3D dielectric tensor (`nTot` entries) to `1 <= nDiag` principal eigenvalues (`nDiag < nTot`) eliminates `nTot - nDiag` cross-terms with `1 ≤ nTot - nDiag`, `nTot - nDiag < nTot`, and `(nTot - nDiag) + nDiag = nTot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Anisotropic-Dielectric Permittivity-Tensor Principal-Axis Decomposition) (Python `0/0/0`, `eb800b8e699baa08`):** exact-Q/integer verification.
