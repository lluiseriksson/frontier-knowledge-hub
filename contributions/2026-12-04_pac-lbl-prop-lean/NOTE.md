# Class-Conditional Coverage from Label Proportions: PAC Calibration without Instance Labels: Constructive Lean 4 Universal Label-Proportion Mixture Coverage Envelope proving marginal coverage `p1 * c1 + p2 * c2` under class proportions `(p1, p2)` is bounded by `[(p1 + p2) * min c1 c2, (p1 + p2) * max c1 c2]`

- **Original Paper:** Dario Augusto Borges Oliveira, Yuri F. Saporito, [arXiv:2612.06183](https://arxiv.org/abs/2612.06183)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`21ac2ed341a9f9d0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_pac_lbl_prop.py`](src/verify_pac_lbl_prop.py), [`lean/PacLblProp.lean`](lean/PacLblProp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dario Augusto Borges Oliveira, Yuri F. Saporito ([arXiv:2612.06183](https://arxiv.org/abs/2612.06183), *Class-Conditional Coverage from Label Proportions: PAC Calibration without Instance Labels*) study Class-Conditional Coverage from Label Proportions: PAC Calibration without Instance Labels.

## Our Verified Contribution

1. **Universal Label-Proportion Mixture Coverage Envelope proving marginal coverage `p1 * c1 + p2 * c2` under class proportions `(p1, p2)` is bounded by `[(p1 + p2) * min c1 c2, (p1 + p2) * max c1 c2]` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Class-Conditional PAC Coverage from Label Proportions Mixture Bound) (Python `0/0/0`, `21ac2ed341a9f9d0`):** exact-Q/integer verification.
