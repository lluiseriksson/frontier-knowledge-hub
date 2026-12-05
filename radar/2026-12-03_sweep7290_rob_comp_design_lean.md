# Sweep #7290 — Robust Property Design Under Composition Uncertainty: Constructive Lean 4 Universal Worst-Case Property Margin proving nominal alloy property `pNom` decomposed into guaranteed worst-case property `pWor` across composition tolerances plus uncertainty margin `1 <= pTol` (`pWor + pTol = pNom`) satisfies `pWor < pNom` and `pNom - pWor = pTol`. (`arXiv:2611.38177`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** C. W. Sinclair, L. Lilensten, F. Mas et al. ([arXiv:2611.38177](https://arxiv.org/abs/2611.38177))
- **Contribution:** `contributions/2026-12-04_rob-comp-design-lean` (#7028)
- **Verification:** Python `0/0/0` (`b7b4fb7f2f76411b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Worst-Case Property Margin proving nominal alloy property `pNom` decomposed into guaranteed worst-case property `pWor` across composition tolerances plus uncertainty margin `1 <= pTol` (`pWor + pTol = pNom`) satisfies `pWor < pNom` and `pNom - pWor = pTol`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Alloy Robust-Design Composition-Uncertainty Worst-Case Margin Conservation) (`0/0/0`):** exact arithmetic audit (`b7b4fb7f2f76411b`).
