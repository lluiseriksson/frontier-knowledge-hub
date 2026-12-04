# Diffusion Adaptation Under Distribution Shifts via Distributionally Robust Optimization: Constructive Lean 4 Universal DRO Ambiguity-Radius Safety Certificate proving tightening empirical diffusion risk (`rEmp2 <= rEmp1`) at fixed shift radius `rho` lowers the certified worst-case risk ceiling `rEmp2 + rho <= rEmp1 + rho` and keeps any shifted target `rShift <= rEmp2 + rho` safely inside the original certificate

- **Original Paper:** Zifan Wang, Amir Mohammad Karimi Mamaghan, Riccardo De Santi, Ya-Ping Hsieh, Stefan Bauer, Michael M. Zavlanos, Andreas Krause, Karl H. Johansson, [arXiv:2612.06059](https://arxiv.org/abs/2612.06059)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0fa20aeb4fb09697`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dro_diff_adapt.py`](src/verify_dro_diff_adapt.py), [`lean/DroDiffAdapt.lean`](lean/DroDiffAdapt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zifan Wang, Amir Mohammad Karimi Mamaghan, Riccardo De Santi, Ya-Ping Hsieh, Stefan Bauer, Michael M. Zavlanos, Andreas Krause, Karl H. Johansson ([arXiv:2612.06059](https://arxiv.org/abs/2612.06059), *Diffusion Adaptation Under Distribution Shifts via Distributionally Robust Optimization*) study Diffusion Adaptation Under Distribution Shifts via Distributionally Robust Optimization.

## Our Verified Contribution

1. **Universal DRO Ambiguity-Radius Safety Certificate proving tightening empirical diffusion risk (`rEmp2 <= rEmp1`) at fixed shift radius `rho` lowers the certified worst-case risk ceiling `rEmp2 + rho <= rEmp1 + rho` and keeps any shifted target `rShift <= rEmp2 + rho` safely inside the original certificate (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Distributionally Robust Diffusion Adaptation Worst-Case Risk Bound) (Python `0/0/0`, `0fa20aeb4fb09697`):** exact-Q/integer verification.
