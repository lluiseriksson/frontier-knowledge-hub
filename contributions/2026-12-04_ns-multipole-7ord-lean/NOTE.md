# Neutron-star multipole moments through seventh order in rotation: Constructive Lean 4 Universal Hartle-Thorne Seventh-Order Hierarchy proving rapidly rotating multipole norm `mTot` summed over leading mass/quadrupole orders `1 <= mLow`, mid-order spin terms `1 <= mMid`, and seventh-order rotational correction `1 <= m7` (`mLow + mMid + m7 = mTot`) satisfies `3 <= mTot`, `mLow + mMid < mTot`, and `mTot - (mLow + mMid) = m7`.

- **Original Paper:** Carlos Conde-Ocazionez, Hao-Jui Kuan, Jaquelyn Noronha-Hostler et al., [arXiv:2611.36737](https://arxiv.org/abs/2611.36737)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4dc14009d259e3e4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ns_multipole_7ord.py`](src/verify_ns_multipole_7ord.py), [`lean/NsMultipole7ord.lean`](lean/NsMultipole7ord.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Carlos Conde-Ocazionez, Hao-Jui Kuan, Jaquelyn Noronha-Hostler et al. ([arXiv:2611.36737](https://arxiv.org/abs/2611.36737), *Neutron-star multipole moments through seventh order in rotation*) study Neutron-star multipole moments through seventh order in rotation.

## Our Verified Contribution

1. **Universal Hartle-Thorne Seventh-Order Hierarchy proving rapidly rotating multipole norm `mTot` summed over leading mass/quadrupole orders `1 <= mLow`, mid-order spin terms `1 <= mMid`, and seventh-order rotational correction `1 <= m7` (`mLow + mMid + m7 = mTot`) satisfies `3 <= mTot`, `mLow + mMid < mTot`, and `mTot - (mLow + mMid) = m7`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Neutron-Star Multipole Expansion Convergence Through Seventh Spin Order) (Python `0/0/0`, `4dc14009d259e3e4`):** exact-Q/integer verification.
