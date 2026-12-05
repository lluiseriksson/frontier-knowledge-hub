# Sweep #6353 — A noise-robust implementation of time-reversal Krylov quantum diagonalization: Constructive Lean 4 Universal Krylov Toeplitz Entry Reduction proving a `2 <= kDim`-dimensional Krylov subspace exploits Toeplitz structure using only `2 * kDim - 1` unique matrix overlaps, strictly fewer than naive `kDim * kDim` (`2 * kDim - 1 < kDim * kDim` for `2 <= kDim`) with `(2 * kDim - 1) + 1 = 2 * kDim`. (`arXiv:2612.05534`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Jesús Cobos, Adam Byrne, Joana Fraxanet, Nicola Mariella, Enrique Rico, Sergiy Zhuk ([arXiv:2612.05534](https://arxiv.org/abs/2612.05534))
- **Contribution:** `contributions/2026-12-04_tr-krylov-qdiag-lean` (#6140)
- **Verification:** Python `0/0/0` (`1adf061c9a070cf8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Krylov Toeplitz Entry Reduction proving a `2 <= kDim`-dimensional Krylov subspace exploits Toeplitz structure using only `2 * kDim - 1` unique matrix overlaps, strictly fewer than naive `kDim * kDim` (`2 * kDim - 1 < kDim * kDim` for `2 <= kDim`) with `(2 * kDim - 1) + 1 = 2 * kDim`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Time-Reversal Krylov Toeplitz-Matrix Measurement Reduction Identity) (`0/0/0`):** exact arithmetic audit (`1adf061c9a070cf8`).
