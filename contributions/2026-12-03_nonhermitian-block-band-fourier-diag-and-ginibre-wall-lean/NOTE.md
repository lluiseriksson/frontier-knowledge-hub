# Poisson & Ginibre Statistics for Non-Hermitian Gaussian Block Band Matrices: Constructive Lean 4 Band-Sparsity Scaling & 2 Zero-Axiom [] Z[i] Fourier Diagonalization & W=sqrt(N) Regime Kernels

- **Original Paper:** Yi Han, [arXiv:2612.04018](https://arxiv.org/abs/2612.04018)
- **Date (UTC):** 2026-12-03T08:16:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`30187baa0856731b`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_nonhermitian_block_band_matrices.py`](src/verify_nonhermitian_block_band_matrices.py), [`lean/NonHermitianBlockBandMatrices.lean`](lean/NonHermitianBlockBandMatrices.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yi Han ([arXiv:2612.04018](https://arxiv.org/abs/2612.04018), *Poisson and Ginibre Statistics for Non-Hermitian Gaussian Block Band Matrices*) proves the bulk local spectral transition of periodic 3-block non-Hermitian Gaussian band matrices from Ginibre (`W / sqrt(N) -> inf`) to Poisson (`W (log N)^{3/2} = o(sqrt(N))`).

## Our Verified Contribution

1. **Universal 3-Block Band Sparsity Law & 2 Zero-Axiom `[]` `Z[i]` Fourier Diagonalization & `W = sqrt(N)` Threshold Kernels (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal 3-block band entry count `m * (3*W^2) = 3*(m*W)*W` and `3*W <= m*W` for all `m >= 3`; (b) **ZERO-AXIOM `[]`** exact `Z[i]` matrix verification `F_4^* A F_4 = 4 * diag(lam_0..lam_3)` and trace conservation `sum lam_r = 4*a_0` for a 4-block non-Hermitian periodic 3-band matrix; and (c) **ZERO-AXIOM `[]`** cleared-integer Ginibre (`W^2 > N`) vs Poisson (`W^2 < N`) regime benchmarks.
2. **Exact `8x8` (`m = 4, W = 2`) `Q[i]` Unitary Block-Circulant Diagonalization & Hilbert-Schmidt Conservation Audit (Python `0/0/0`):** Verifies `U^* U = I_8`, exact block-diagonalization into 4 non-Hermitian `2x2` blocks `B_0 + i^r B_1 + (-i)^r B_{-1}`, and exact trace + Frobenius conservation.
