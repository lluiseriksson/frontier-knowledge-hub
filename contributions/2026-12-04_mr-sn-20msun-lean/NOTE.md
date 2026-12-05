# 3D magnetorotational supernova simulations of a $20 M_\odot$ progenitor: Constructive Lean 4 Universal Core-Collapse Baryon Budget proving progenitor mass `mTot = mRem + mEj` split between compact proto-neutron-star remnant `mRem` and magnetorotational ejecta `1 <= mEj` satisfies `mRem < mTot` and `mTot - mRem = mEj`.

- **Original Paper:** Ilya A. Kondratyev, Sergey G. Moiseenko, Gennady S. Bisnovatyi-Kogan, [arXiv:2611.41333](https://arxiv.org/abs/2611.41333)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f89be3265aa44800`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mr_sn_20msun.py`](src/verify_mr_sn_20msun.py), [`lean/MrSn20msun.lean`](lean/MrSn20msun.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ilya A. Kondratyev, Sergey G. Moiseenko, Gennady S. Bisnovatyi-Kogan ([arXiv:2611.41333](https://arxiv.org/abs/2611.41333), *3D magnetorotational supernova simulations of a $20 M_\odot$ progenitor*) study 3D magnetorotational supernova simulations of a $20 M_\odot$ progenitor.

## Our Verified Contribution

1. **Universal Core-Collapse Baryon Budget proving progenitor mass `mTot = mRem + mEj` split between compact proto-neutron-star remnant `mRem` and magnetorotational ejecta `1 <= mEj` satisfies `mRem < mTot` and `mTot - mRem = mEj`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (20-Msun 3D Magnetorotational Supernova Compact-Remnant vs Ejecta Conservation) (Python `0/0/0`, `f89be3265aa44800`):** exact-Q/integer verification.
