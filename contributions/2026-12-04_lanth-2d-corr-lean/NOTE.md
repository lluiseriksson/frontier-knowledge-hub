# Interplay of Electronic Correlations and Magnetism in Two-Dimensional Lanthanides: Constructive Lean 4 Universal 4f-spd Moment Conservation proving total atomic magnetic moment `mTot` decomposed into localized correlated 4f moment `mF` and polarized conduction spd moment `1 <= mSpd` (`mF + mSpd = mTot`) satisfies `mF < mTot` and `mTot - mF = mSpd`.

- **Original Paper:** Alireza Shabani, Kristian S. Thygesen, Thomas Olsen, [arXiv:2611.37449](https://arxiv.org/abs/2611.37449)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f3330bd5b4b95a75`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_lanth_2d_corr.py`](src/verify_lanth_2d_corr.py), [`lean/Lanth2dCorr.lean`](lean/Lanth2dCorr.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Alireza Shabani, Kristian S. Thygesen, Thomas Olsen ([arXiv:2611.37449](https://arxiv.org/abs/2611.37449), *Interplay of Electronic Correlations and Magnetism in Two-Dimensional Lanthanides*) study Interplay of Electronic Correlations and Magnetism in Two-Dimensional Lanthanides.

## Our Verified Contribution

1. **Universal 4f-spd Moment Conservation proving total atomic magnetic moment `mTot` decomposed into localized correlated 4f moment `mF` and polarized conduction spd moment `1 <= mSpd` (`mF + mSpd = mTot`) satisfies `mF < mTot` and `mTot - mF = mSpd`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Two-Dimensional Lanthanide 4f-Core vs Itinerant-spd Magnetic-Moment Partition) (Python `0/0/0`, `f3330bd5b4b95a75`):** exact-Q/integer verification.
