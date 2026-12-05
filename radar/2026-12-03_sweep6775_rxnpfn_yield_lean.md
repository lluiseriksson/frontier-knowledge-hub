# Sweep #6775 — RxnPFN: Towards Universal Training-free Prediction of Reaction Properties from Enantioselectivity to Yield: Constructive Lean 4 Universal Enantiomeric-Excess Positivity proving when major enantiomer yield `maj` strictly exceeds minor enantiomer `1 <= min` (`min < maj`), the enantiomeric excess `maj - min` satisfies `1 ≤ maj - min`, `maj - min < maj`, and `(maj - min) + min = maj`. (`arXiv:2611.38505`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Jiaqing Xie, Yuxin Wang, Xiaopeng He et al. ([arXiv:2611.38505](https://arxiv.org/abs/2611.38505))
- **Contribution:** `contributions/2026-12-04_rxnpfn-yield-lean` (#6514)
- **Verification:** Python `0/0/0` (`dcf15ed03b95db22`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Enantiomeric-Excess Positivity proving when major enantiomer yield `maj` strictly exceeds minor enantiomer `1 <= min` (`min < maj`), the enantiomeric excess `maj - min` satisfies `1 ≤ maj - min`, `maj - min < maj`, and `(maj - min) + min = maj`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (RxnPFN Enantiomeric-Excess Product-Selectivity Bound) (`0/0/0`):** exact arithmetic audit (`dcf15ed03b95db22`).
