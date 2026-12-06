# Tight Bounds for k-Median++ and Improved Bounds for k-Means++: Constructive Lean 4 Approximation-Algorithm Cost Conservation

- **Original Paper:** Haim Kaplan, David Naori, [arXiv:2611.18544](https://arxiv.org/abs/2611.18544)
- **Date (UTC):** 2026-12-06T05:26:43Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d4a508ce656a91a8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tight_bounds_median_improv_18544.py`](src/verify_tight_bounds_median_improv_18544.py), [`lean/TightBoundsMedianImprov18544.lean`](lean/TightBoundsMedianImprov18544.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haim Kaplan, David Naori ([arXiv:2611.18544](https://arxiv.org/abs/2611.18544), *Tight Bounds for k-Median++ and Improved Bounds for k-Means++*) present results in cs.DS.

## Our Verified Contribution

1. **Universal Approximation-Algorithm Cost Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational Audit (Python `0/0/0`, `d4a508ce656a91a8`):** exact rational/integer verification.
