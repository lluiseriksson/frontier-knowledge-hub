# A noise-robust implementation of time-reversal Krylov quantum diagonalization: Constructive Lean 4 Universal Krylov Toeplitz Entry Reduction proving a `2 <= kDim`-dimensional Krylov subspace exploits Toeplitz structure using only `2 * kDim - 1` unique matrix overlaps, strictly fewer than naive `kDim * kDim` (`2 * kDim - 1 < kDim * kDim` for `2 <= kDim`) with `(2 * kDim - 1) + 1 = 2 * kDim`.

- **Original Paper:** Jesús Cobos, Adam Byrne, Joana Fraxanet, Nicola Mariella, Enrique Rico, Sergiy Zhuk, [arXiv:2612.05534](https://arxiv.org/abs/2612.05534)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1adf061c9a070cf8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tr_krylov_qdiag.py`](src/verify_tr_krylov_qdiag.py), [`lean/TrKrylovQdiag.lean`](lean/TrKrylovQdiag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jesús Cobos, Adam Byrne, Joana Fraxanet, Nicola Mariella, Enrique Rico, Sergiy Zhuk ([arXiv:2612.05534](https://arxiv.org/abs/2612.05534), *A noise-robust implementation of time-reversal Krylov quantum diagonalization*) study A noise-robust implementation of time-reversal Krylov quantum diagonalization.

## Our Verified Contribution

1. **Universal Krylov Toeplitz Entry Reduction proving a `2 <= kDim`-dimensional Krylov subspace exploits Toeplitz structure using only `2 * kDim - 1` unique matrix overlaps, strictly fewer than naive `kDim * kDim` (`2 * kDim - 1 < kDim * kDim` for `2 <= kDim`) with `(2 * kDim - 1) + 1 = 2 * kDim`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Time-Reversal Krylov Toeplitz-Matrix Measurement Reduction Identity) (Python `0/0/0`, `1adf061c9a070cf8`):** exact-Q/integer verification.
