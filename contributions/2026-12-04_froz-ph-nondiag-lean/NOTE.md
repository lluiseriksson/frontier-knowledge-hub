# Frozen Phonons on Dense $\mathbf{q}$-Grids Using Minimal Sets of Non-Diagonal Supercells: Constructive Lean 4 Universal Non-Diagonal Supercell Savings proving maximal non-diagonal supercell size `1 <= nNd` strictly smaller than conventional diagonal `q`-grid supercell `nDiag` (`nNd < nDiag`) cuts supercell atoms by `nDiag - nNd` with `1 ≤ nDiag - nNd`, `nDiag - nNd < nDiag`, and `(nDiag - nNd) + nNd = nDiag`.

- **Original Paper:** Sebastian Riis Thomsen, [arXiv:2611.34638](https://arxiv.org/abs/2611.34638)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2870e08a80016e81`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_froz_ph_nondiag.py`](src/verify_froz_ph_nondiag.py), [`lean/FrozPhNondiag.lean`](lean/FrozPhNondiag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sebastian Riis Thomsen ([arXiv:2611.34638](https://arxiv.org/abs/2611.34638), *Frozen Phonons on Dense $\mathbf{q}$-Grids Using Minimal Sets of Non-Diagonal Supercells*) study Frozen Phonons on Dense $\mathbf{q}$-Grids Using Minimal Sets of Non-Diagonal Supercells.

## Our Verified Contribution

1. **Universal Non-Diagonal Supercell Savings proving maximal non-diagonal supercell size `1 <= nNd` strictly smaller than conventional diagonal `q`-grid supercell `nDiag` (`nNd < nDiag`) cuts supercell atoms by `nDiag - nNd` with `1 ≤ nDiag - nNd`, `nDiag - nNd < nDiag`, and `(nDiag - nNd) + nNd = nDiag`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Non-Diagonal Supercell Minimal Frozen-Phonon Supercell-Volume Reduction Bound) (Python `0/0/0`, `2870e08a80016e81`):** exact-Q/integer verification.
