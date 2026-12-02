# Sweep #381 — Discrete FUP for Cantor Sets in Higher Dimension: Exact Z_2^3 70-Alphabet Classification (6 Self-Orthogonal Planes vs 64 FUP-Gapped), Sylvester Gap & Lean 4 Formalization (`arXiv:2612.01951`)

- **Date (UTC):** 2026-12-02T17:49:41Z
- **Original author(s):** Zhirui Li & Hong Zhang (Tsinghua University) ([arXiv:2612.01951](https://arxiv.org/abs/2612.01951))
- **Contribution:** `contributions/2026-12-02_discrete-fup-higher-dim-z2-cube-classification-and-sylvester-gap` (#363)
- **Verification:** Python `0/0/0` (`6b2cf19e618efd35`), Lean 4.36.0 `4/4` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Complete Exact `Z_2^3` Classification of All `C(8, 4) = 70` 4-Element Symmetric Alphabets:** proves via exact rational `LDL^T` certification that EXACTLY the `6` self-orthogonal affine 2-planes (even-weight normals `{3, 5, 6}`) attain norm `1`, while ALL `64` remaining alphabets satisfy `lambda_max <= 15/16 < 1` (strict exponential FUP decay!).
  - **Zero-Axiom Sylvester Minor Spectral-Gap Certificate & Exact Necessity Witness:** proves in Lean 4 that `A = {4,5,6,7}, B = {3,7}` concentrates 100% Fourier energy in `B` (norm 1), while non-orthogonal `A = B = {0,1,2,4}` has strictly positive Sylvester minors `(7, 33, 119, 49) > 0` for `16*(15/16*I - G_0)`, plus universal sub-multiplicativity decay.
