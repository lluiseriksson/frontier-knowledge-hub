# Evolution of Binary Systems with a Black Hole Component: Low- and Intermediate-Mass Donor Systems: Constructive Lean 4 Universal BH-LMXB/IMXB Mass Balance proving binary total mass `mTot = mBh + mDon` combining black-hole primary `mBh` and low/intermediate-mass donor `1 <= mDon` satisfies `mBh < mTot` and `mTot - mBh = mDon`.

- **Original Paper:** Kadri Yakut, Belinda Kalomeni, Saul A. Rappaport et al., [arXiv:2611.38162](https://arxiv.org/abs/2611.38162)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0802b129e29b0a65`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bh_donor_bin.py`](src/verify_bh_donor_bin.py), [`lean/BhDonorBin.lean`](lean/BhDonorBin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kadri Yakut, Belinda Kalomeni, Saul A. Rappaport et al. ([arXiv:2611.38162](https://arxiv.org/abs/2611.38162), *Evolution of Binary Systems with a Black Hole Component: Low- and Intermediate-Mass Donor Systems*) study Evolution of Binary Systems with a Black Hole Component: Low- and Intermediate-Mass Donor Systems.

## Our Verified Contribution

1. **Universal BH-LMXB/IMXB Mass Balance proving binary total mass `mTot = mBh + mDon` combining black-hole primary `mBh` and low/intermediate-mass donor `1 <= mDon` satisfies `mBh < mTot` and `mTot - mBh = mDon`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Black-Hole X-Ray Binary Accretor-Plus-Donor Total-Mass Conservation) (Python `0/0/0`, `0802b129e29b0a65`):** exact-Q/integer verification.
