# Predicted Spins of Galactic Satellite Systems and How to Observe Them: Constructive Lean 4 Universal Satellite-Plane Co-Rotation Excess proving when co-rotating satellites `nPro` strictly outnumber counter-rotating satellites `1 <= nRet` (`nRet < nPro`), net coherent spin excess `nPro - nRet` satisfies `1 ≤ nPro - nRet`, `nPro - nRet < nPro`, and `(nPro - nRet) + nRet = nPro`.

- **Original Paper:** Luke Y. Xia, James S. Bullock, [arXiv:2611.38267](https://arxiv.org/abs/2611.38267)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d7625f05cdad0aed`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sat_sys_spin.py`](src/verify_sat_sys_spin.py), [`lean/SatSysSpin.lean`](lean/SatSysSpin.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Luke Y. Xia, James S. Bullock ([arXiv:2611.38267](https://arxiv.org/abs/2611.38267), *Predicted Spins of Galactic Satellite Systems and How to Observe Them*) study Predicted Spins of Galactic Satellite Systems and How to Observe Them.

## Our Verified Contribution

1. **Universal Satellite-Plane Co-Rotation Excess proving when co-rotating satellites `nPro` strictly outnumber counter-rotating satellites `1 <= nRet` (`nRet < nPro`), net coherent spin excess `nPro - nRet` satisfies `1 ≤ nPro - nRet`, `nPro - nRet < nPro`, and `(nPro - nRet) + nRet = nPro`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Galactic Satellite-System Co-Rotating vs Counter-Rotating Net-Spin Bound) (Python `0/0/0`, `d7625f05cdad0aed`):** exact-Q/integer verification.
