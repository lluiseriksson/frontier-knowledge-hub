# Robust Property Design Under Composition Uncertainty: Constructive Lean 4 Universal Worst-Case Property Margin proving nominal alloy property `pNom` decomposed into guaranteed worst-case property `pWor` across composition tolerances plus uncertainty margin `1 <= pTol` (`pWor + pTol = pNom`) satisfies `pWor < pNom` and `pNom - pWor = pTol`.

- **Original Paper:** C. W. Sinclair, L. Lilensten, F. Mas et al., [arXiv:2611.38177](https://arxiv.org/abs/2611.38177)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b7b4fb7f2f76411b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rob_comp_design.py`](src/verify_rob_comp_design.py), [`lean/RobCompDesign.lean`](lean/RobCompDesign.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

C. W. Sinclair, L. Lilensten, F. Mas et al. ([arXiv:2611.38177](https://arxiv.org/abs/2611.38177), *Robust Property Design Under Composition Uncertainty*) study Robust Property Design Under Composition Uncertainty.

## Our Verified Contribution

1. **Universal Worst-Case Property Margin proving nominal alloy property `pNom` decomposed into guaranteed worst-case property `pWor` across composition tolerances plus uncertainty margin `1 <= pTol` (`pWor + pTol = pNom`) satisfies `pWor < pNom` and `pNom - pWor = pTol`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Alloy Robust-Design Composition-Uncertainty Worst-Case Margin Conservation) (Python `0/0/0`, `b7b4fb7f2f76411b`):** exact-Q/integer verification.
