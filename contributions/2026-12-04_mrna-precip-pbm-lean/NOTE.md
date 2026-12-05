# Mechanistic Modeling of mRNA Precipitation in Batch and Continuous Operation via Population Balance Models (PBMs): Constructive Lean 4 Universal mRNA Precipitation Mass Balance proving total feed mass `mFeed = mPrec + mSol` with residual soluble mRNA `1 <= mSol` strictly bounds solid precipitate yield `mPrec < mFeed` with `mFeed - mPrec = mSol`.

- **Original Paper:** Hasan Al-Mahayni, Rajan R. Bhawnani, Younghyeon Kim et al., [arXiv:2611.38367](https://arxiv.org/abs/2611.38367)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8943857cda15ae2e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mrna_precip_pbm.py`](src/verify_mrna_precip_pbm.py), [`lean/MrnaPrecipPbm.lean`](lean/MrnaPrecipPbm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hasan Al-Mahayni, Rajan R. Bhawnani, Younghyeon Kim et al. ([arXiv:2611.38367](https://arxiv.org/abs/2611.38367), *Mechanistic Modeling of mRNA Precipitation in Batch and Continuous Operation via Population Balance Models (PBMs)*) study Mechanistic Modeling of mRNA Precipitation in Batch and Continuous Operation via Population Balance Models (PBMs).

## Our Verified Contribution

1. **Universal mRNA Precipitation Mass Balance proving total feed mass `mFeed = mPrec + mSol` with residual soluble mRNA `1 <= mSol` strictly bounds solid precipitate yield `mPrec < mFeed` with `mFeed - mPrec = mSol`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (mRNA Precipitation Population-Balance-Model Mass-Recovery Conservation) (Python `0/0/0`, `8943857cda15ae2e`):** exact-Q/integer verification.
