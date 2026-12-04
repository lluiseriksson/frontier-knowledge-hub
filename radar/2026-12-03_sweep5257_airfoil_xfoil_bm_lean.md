# Sweep #5257 — A matched-budget benchmark of airfoil parameterizations with XFOIL verification and a database-lookup baseline: Constructive Lean 4 Universal Matched-Budget CFD Conservation proving valid XFOIL-converged airfoil evaluations `nConv` plus non-converged geometries `nDiv` (`nConv + nDiv = nBud`) satisfy `nConv <= nBud ∧ nBud - nConv = nDiv` (`arXiv:2612.05269`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Shaoliang Yang, Jun Wang ([arXiv:2612.05269](https://arxiv.org/abs/2612.05269))
- **Contribution:** `contributions/2026-12-04_airfoil-xfoil-bm-lean` (#5093)
- **Verification:** Python `0/0/0` (`1081d779fc2f55d2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Matched-Budget CFD Conservation proving valid XFOIL-converged airfoil evaluations `nConv` plus non-converged geometries `nDiv` (`nConv + nDiv = nBud`) satisfy `nConv <= nBud ∧ nBud - nConv = nDiv` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Matched-Budget Airfoil Parameterization XFOIL-Verification Budget Conservation) (`0/0/0`):** exact arithmetic audit (`1081d779fc2f55d2`).
