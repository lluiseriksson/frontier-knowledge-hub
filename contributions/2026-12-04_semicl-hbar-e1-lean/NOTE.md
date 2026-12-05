# How Accurate Is the Semiclassical Expansion to First Order in Planck's Constant for the Energy Far from the Classical Limit?: Constructive Lean 4 Universal First-Order Residual Contraction proving monotone semiclassical approximation `eCl < eSc1 < eEx` strictly reduces absolute error `eEx - eSc1 < eEx - eCl` by exact first-order correction `(eEx - eSc1) + (eSc1 - eCl) = eEx - eCl`.

- **Original Paper:** Cody H. Woods, Griffin Barnett, John P. Perdew, [arXiv:2612.04856](https://arxiv.org/abs/2612.04856)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a8cc8b2f78addf06`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_semicl_hbar_e1.py`](src/verify_semicl_hbar_e1.py), [`lean/SemiclHbarE1.lean`](lean/SemiclHbarE1.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Cody H. Woods, Griffin Barnett, John P. Perdew ([arXiv:2612.04856](https://arxiv.org/abs/2612.04856), *How Accurate Is the Semiclassical Expansion to First Order in Planck's Constant for the Energy Far from the Classical Limit?*) study How Accurate Is the Semiclassical Expansion to First Order in Planck's Constant for the Energy Far from the Classical Limit?.

## Our Verified Contribution

1. **Universal First-Order Residual Contraction proving monotone semiclassical approximation `eCl < eSc1 < eEx` strictly reduces absolute error `eEx - eSc1 < eEx - eCl` by exact first-order correction `(eEx - eSc1) + (eSc1 - eCl) = eEx - eCl`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (First-Order Semiclassical Planck-Constant Energy Residual Reduction) (Python `0/0/0`, `a8cc8b2f78addf06`):** exact-Q/integer verification.
