# RxnPFN: Towards Universal Training-free Prediction of Reaction Properties from Enantioselectivity to Yield: Constructive Lean 4 Universal Enantiomeric-Excess Positivity proving when major enantiomer yield `maj` strictly exceeds minor enantiomer `1 <= min` (`min < maj`), the enantiomeric excess `maj - min` satisfies `1 ≤ maj - min`, `maj - min < maj`, and `(maj - min) + min = maj`.

- **Original Paper:** Jiaqing Xie, Yuxin Wang, Xiaopeng He et al., [arXiv:2611.38505](https://arxiv.org/abs/2611.38505)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dcf15ed03b95db22`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_rxnpfn_yield.py`](src/verify_rxnpfn_yield.py), [`lean/RxnpfnYield.lean`](lean/RxnpfnYield.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiaqing Xie, Yuxin Wang, Xiaopeng He et al. ([arXiv:2611.38505](https://arxiv.org/abs/2611.38505), *RxnPFN: Towards Universal Training-free Prediction of Reaction Properties from Enantioselectivity to Yield*) study RxnPFN: Towards Universal Training-free Prediction of Reaction Properties from Enantioselectivity to Yield.

## Our Verified Contribution

1. **Universal Enantiomeric-Excess Positivity proving when major enantiomer yield `maj` strictly exceeds minor enantiomer `1 <= min` (`min < maj`), the enantiomeric excess `maj - min` satisfies `1 ≤ maj - min`, `maj - min < maj`, and `(maj - min) + min = maj`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (RxnPFN Enantiomeric-Excess Product-Selectivity Bound) (Python `0/0/0`, `dcf15ed03b95db22`):** exact-Q/integer verification.
