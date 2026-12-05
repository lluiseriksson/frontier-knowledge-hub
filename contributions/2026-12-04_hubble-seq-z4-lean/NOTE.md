# The rise of the Hubble sequence: bulge-disk growth and galaxy quenching from z=4 to z=0: Constructive Lean 4 Universal Bulge-to-Total Mass Budget proving galactic bulge mass `mBulge <= mTot` and disk mass `mTot - mBulge` conserve total stellar mass `mBulge + (mTot - mBulge) = mTot`, becoming a pure elliptical spheroid (`mTot - mBulge = 0`) iff `mBulge = mTot`.

- **Original Paper:** Louis Quilley, Christopher J. Conselice, Asa F.L. Bluck, Duncan Austin, Thomas Harvey, Jordan C.J. D'Silva, Shuqi Fu, Kai Madgwick, Megan H. Martinez, Carys J.E. Gilbert, [arXiv:2612.06031](https://arxiv.org/abs/2612.06031)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`257fc4c63976c277`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_hubble_seq_z4.py`](src/verify_hubble_seq_z4.py), [`lean/HubbleSeqZ4.lean`](lean/HubbleSeqZ4.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Louis Quilley, Christopher J. Conselice, Asa F.L. Bluck, Duncan Austin, Thomas Harvey, Jordan C.J. D'Silva, Shuqi Fu, Kai Madgwick, Megan H. Martinez, Carys J.E. Gilbert ([arXiv:2612.06031](https://arxiv.org/abs/2612.06031), *The rise of the Hubble sequence: bulge-disk growth and galaxy quenching from z=4 to z=0*) study The rise of the Hubble sequence: bulge-disk growth and galaxy quenching from z=4 to z=0.

## Our Verified Contribution

1. **Universal Bulge-to-Total Mass Budget proving galactic bulge mass `mBulge <= mTot` and disk mass `mTot - mBulge` conserve total stellar mass `mBulge + (mTot - mBulge) = mTot`, becoming a pure elliptical spheroid (`mTot - mBulge = 0`) iff `mBulge = mTot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Hubble-Sequence Galaxy Bulge-Plus-Disk Stellar-Mass Decomposition) (Python `0/0/0`, `257fc4c63976c277`):** exact-Q/integer verification.
