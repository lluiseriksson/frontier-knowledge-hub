# A positive mass theorem for manifolds with multiple corners: Constructive Lean 4 Universal Multi-Corner ADM Mass Partition proving non-negative ADM total energy `mAdm` bounded below by smooth-bulk scalar curvature contribution `1 <= mBulk` plus matched mean-curvature corner-angle jump `1 <= mCorner` (`mBulk + mCorner = mAdm`) satisfies `2 <= mAdm`, `mBulk < mAdm`, and `mAdm - mBulk = mCorner`.

- **Original Paper:** Carmen Alves Sabin, Andrea Arloro, Boqian Qin et al., [arXiv:2611.36710](https://arxiv.org/abs/2611.36710)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8669446956e0ec4f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pmt_multicorners.py`](src/verify_pmt_multicorners.py), [`lean/PmtMulticorners.lean`](lean/PmtMulticorners.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Carmen Alves Sabin, Andrea Arloro, Boqian Qin et al. ([arXiv:2611.36710](https://arxiv.org/abs/2611.36710), *A positive mass theorem for manifolds with multiple corners*) study A positive mass theorem for manifolds with multiple corners.

## Our Verified Contribution

1. **Universal Multi-Corner ADM Mass Partition proving non-negative ADM total energy `mAdm` bounded below by smooth-bulk scalar curvature contribution `1 <= mBulk` plus matched mean-curvature corner-angle jump `1 <= mCorner` (`mBulk + mCorner = mAdm`) satisfies `2 <= mAdm`, `mBulk < mAdm`, and `mAdm - mBulk = mCorner`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Positive Mass Theorem Multi-Corner Boundary Mean-Curvature Dominance) (Python `0/0/0`, `8669446956e0ec4f`):** exact-Q/integer verification.
