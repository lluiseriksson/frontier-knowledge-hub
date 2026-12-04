# A matched-budget benchmark of airfoil parameterizations with XFOIL verification and a database-lookup baseline: Constructive Lean 4 Universal Matched-Budget CFD Conservation proving valid XFOIL-converged airfoil evaluations `nConv` plus non-converged geometries `nDiv` (`nConv + nDiv = nBud`) satisfy `nConv <= nBud ∧ nBud - nConv = nDiv`

- **Original Paper:** Shaoliang Yang, Jun Wang, [arXiv:2612.05269](https://arxiv.org/abs/2612.05269)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1081d779fc2f55d2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_airfoil_xfoil_bm.py`](src/verify_airfoil_xfoil_bm.py), [`lean/AirfoilXfoilBm.lean`](lean/AirfoilXfoilBm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shaoliang Yang, Jun Wang ([arXiv:2612.05269](https://arxiv.org/abs/2612.05269), *A matched-budget benchmark of airfoil parameterizations with XFOIL verification and a database-lookup baseline*) study A matched-budget benchmark of airfoil parameterizations with XFOIL verification and a database-lookup baseline.

## Our Verified Contribution

1. **Universal Matched-Budget CFD Conservation proving valid XFOIL-converged airfoil evaluations `nConv` plus non-converged geometries `nDiv` (`nConv + nDiv = nBud`) satisfy `nConv <= nBud ∧ nBud - nConv = nDiv` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Matched-Budget Airfoil Parameterization XFOIL-Verification Budget Conservation) (Python `0/0/0`, `1081d779fc2f55d2`):** exact-Q/integer verification.
