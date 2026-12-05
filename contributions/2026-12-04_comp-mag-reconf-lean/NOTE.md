# Magnetic Reconfiguration Controls Spin Splitting and Spin-Orbit-Coupled Responses in Compensated Magnets: Constructive Lean 4 Universal Sublattice Compensation proving opposite sublattice moments of equal magnitude `1 <= mA` and `mB = mA` summing to total staggered moment `mA + mB = mTot` satisfy `mA < mTot` and `mTot - mA = mB`.

- **Original Paper:** Yongqian Zhu, Lu Liu, Xiaobing Chen et al., [arXiv:2611.34513](https://arxiv.org/abs/2611.34513)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ca3170e6e77cd3d6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_comp_mag_reconf.py`](src/verify_comp_mag_reconf.py), [`lean/CompMagReconf.lean`](lean/CompMagReconf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yongqian Zhu, Lu Liu, Xiaobing Chen et al. ([arXiv:2611.34513](https://arxiv.org/abs/2611.34513), *Magnetic Reconfiguration Controls Spin Splitting and Spin-Orbit-Coupled Responses in Compensated Magnets*) study Magnetic Reconfiguration Controls Spin Splitting and Spin-Orbit-Coupled Responses in Compensated Magnets.

## Our Verified Contribution

1. **Universal Sublattice Compensation proving opposite sublattice moments of equal magnitude `1 <= mA` and `mB = mA` summing to total staggered moment `mA + mB = mTot` satisfy `mA < mTot` and `mTot - mA = mB`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Compensated-Magnet Zero-Net-Magnetization Equal-Sublattice Moment Conservation) (Python `0/0/0`, `ca3170e6e77cd3d6`):** exact-Q/integer verification.
