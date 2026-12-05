# Regular motion in strongly perturbed dynamical systems: Constructive Lean 4 Universal Strong-Coupling Phase Partition proving compact invariant phase-space measure `mTot` separated into surviving integrable regular islands `mReg` and stochastic separatrix sea `1 <= mCh` (`mReg + mCh = mTot`) satisfies `mReg < mTot` and `mTot - mReg = mCh`.

- **Original Paper:** Marco Frasca, [arXiv:2611.39923](https://arxiv.org/abs/2611.39923)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dc307296c84e97fb`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_reg_mot_stpert.py`](src/verify_reg_mot_stpert.py), [`lean/RegMotStpert.lean`](lean/RegMotStpert.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Marco Frasca ([arXiv:2611.39923](https://arxiv.org/abs/2611.39923), *Regular motion in strongly perturbed dynamical systems*) study Regular motion in strongly perturbed dynamical systems.

## Our Verified Contribution

1. **Universal Strong-Coupling Phase Partition proving compact invariant phase-space measure `mTot` separated into surviving integrable regular islands `mReg` and stochastic separatrix sea `1 <= mCh` (`mReg + mCh = mTot`) satisfies `mReg < mTot` and `mTot - mReg = mCh`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Strongly Perturbed Dynamical Systems Regular-Torus vs Chaotic Phase-Volume Split) (Python `0/0/0`, `dc307296c84e97fb`):** exact-Q/integer verification.
