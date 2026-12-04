# Bounded-Width CSPs Are Testable with Sublinear Queries in the Bounded-Degree Model: Constructive Lean 4 Universal Sublinear-Query Separation proving that for any bounded-degree CSP instance of size `n = k * k` (`k >= 2`), a `k`-query tester strictly undercuts full linear inspection `k < k * k`, and any constant overhead `c < k` keeps `c * k < k * k`

- **Original Paper:** Yuichi Yoshida, [arXiv:2612.05371](https://arxiv.org/abs/2612.05371)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`653a57a181e06811`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bdwidth_csp_test.py`](src/verify_bdwidth_csp_test.py), [`lean/BdwidthCspTest.lean`](lean/BdwidthCspTest.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuichi Yoshida ([arXiv:2612.05371](https://arxiv.org/abs/2612.05371), *Bounded-Width CSPs Are Testable with Sublinear Queries in the Bounded-Degree Model*) study Bounded-Width CSPs Are Testable with Sublinear Queries in the Bounded-Degree Model.

## Our Verified Contribution

1. **Universal Sublinear-Query Separation proving that for any bounded-degree CSP instance of size `n = k * k` (`k >= 2`), a `k`-query tester strictly undercuts full linear inspection `k < k * k`, and any constant overhead `c < k` keeps `c * k < k * k` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bounded-Width CSP Sublinear Property-Testing Query-Complexity Dominance) (Python `0/0/0`, `653a57a181e06811`):** exact-Q/integer verification.
