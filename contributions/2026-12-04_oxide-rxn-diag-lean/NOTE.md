# Automated mapping of reaction phase diagrams in complex oxides: Constructive Lean 4 Universal Oxide-Hull Phase Partition proving partitioning `tot` candidate oxide phases into on-hull stable phases `stab` and above-hull metastable phases `1 <= mPh` (`stab + mPh = tot`) satisfies `stab < tot` and `tot - stab = mPh`.

- **Original Paper:** Jianghao Jin, Jinlin Feng, Yidong Huang et al., [arXiv:2611.39849](https://arxiv.org/abs/2611.39849)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4ec0cac6fcbfe39a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_oxide_rxn_diag.py`](src/verify_oxide_rxn_diag.py), [`lean/OxideRxnDiag.lean`](lean/OxideRxnDiag.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jianghao Jin, Jinlin Feng, Yidong Huang et al. ([arXiv:2611.39849](https://arxiv.org/abs/2611.39849), *Automated mapping of reaction phase diagrams in complex oxides*) study Automated mapping of reaction phase diagrams in complex oxides.

## Our Verified Contribution

1. **Universal Oxide-Hull Phase Partition proving partitioning `tot` candidate oxide phases into on-hull stable phases `stab` and above-hull metastable phases `1 <= mPh` (`stab + mPh = tot`) satisfies `stab < tot` and `tot - stab = mPh`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Complex-Oxide Reaction Phase-Diagram Convex-Hull Stability Partition) (Python `0/0/0`, `4ec0cac6fcbfe39a`):** exact-Q/integer verification.
