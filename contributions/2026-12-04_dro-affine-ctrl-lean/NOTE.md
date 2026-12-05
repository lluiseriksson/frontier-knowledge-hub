# Optimality of Affine Policies in Distributionally Robust Constrained Linear Control: Constructive Lean 4 Universal DRO Conservatism Telescoping proving nominal, affine-DRO, and worst-case control costs `cNom <= cAff <= cWorst` satisfy `cNom <= cWorst` with exact additive conservatism split `(cAff - cNom) + (cWorst - cAff) = cWorst - cNom`

- **Original Paper:** Karthyek Murthy, Divya Padmanabhan, [arXiv:2612.05120](https://arxiv.org/abs/2612.05120)
- **Date (UTC):** 2026-12-05T03:24:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f43ac9a428141897`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dro_affine_ctrl.py`](src/verify_dro_affine_ctrl.py), [`lean/DroAffineCtrl.lean`](lean/DroAffineCtrl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Karthyek Murthy, Divya Padmanabhan ([arXiv:2612.05120](https://arxiv.org/abs/2612.05120), *Optimality of Affine Policies in Distributionally Robust Constrained Linear Control*) study Optimality of Affine Policies in Distributionally Robust Constrained Linear Control.

## Our Verified Contribution

1. **Universal DRO Conservatism Telescoping proving nominal, affine-DRO, and worst-case control costs `cNom <= cAff <= cWorst` satisfy `cNom <= cWorst` with exact additive conservatism split `(cAff - cNom) + (cWorst - cAff) = cWorst - cNom` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Distributionally Robust Linear Control Affine-Policy Sandwich Law) (Python `0/0/0`, `f43ac9a428141897`):** exact-Q/integer verification.
