# Continuous Color Equivariance in Log-Odds Space for Robust Image Recognition: Constructive Lean 4 Universal log-odds equivariance proving adding a uniform color-transform bias `c` to two class log-odds preserves their exact decision margin (`(lA + c) - (lB + c) = lA - lB`)

- **Original Paper:** Zhikun Xu, Yulong Yang, Christine Allen-Blanchette, [arXiv:2612.01023](https://arxiv.org/abs/2612.01023)
- **Date (UTC):** 2026-12-04T12:05:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2d2892d7848661f6`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_colorequiv_logodds.py`](src/verify_colorequiv_logodds.py), [`lean/ColorequivLogodds.lean`](lean/ColorequivLogodds.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zhikun Xu, Yulong Yang, Christine Allen-Blanchette ([arXiv:2612.01023](https://arxiv.org/abs/2612.01023), *Continuous Color Equivariance in Log-Odds Space for Robust Image Recognition*) study Continuous Color Equivariance in Log-Odds Space for Robust Image Recognition.

## Our Verified Contribution

1. **Universal log-odds equivariance proving adding a uniform color-transform bias `c` to two class log-odds preserves their exact decision margin (`(lA + c) - (lB + c) = lA - lB`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Log-Odds Continuous Color-Equivariance Margin Invariance) (Python `0/0/0`, `2d2892d7848661f6`):** exact-Q/integer verification.
