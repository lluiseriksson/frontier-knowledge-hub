# Dimension-free estimates for Stein's maximal functions: Constructive Lean 4 Universal Wang-Nie Threshold Monotonicity ((3-d)/2 < 0 for d>=4) & Exponent-Window Positivity

- **Original Paper:** Panwang Wang, Xudong Nie, [arXiv:2612.00719](https://arxiv.org/abs/2612.00719)
- **Date (UTC):** 2026-12-03T17:03:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aa655dbcca5bd328`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_stein_max_dimfree.py`](src/verify_stein_max_dimfree.py), [`lean/SteinMaxDimfree.lean`](lean/SteinMaxDimfree.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Panwang Wang, Xudong Nie ([arXiv:2612.00719](https://arxiv.org/abs/2612.00719), *Dimension-free estimates for Stein's maximal functions*) prove dimension-free L^p bounds for Stein's maximal functions M^alpha for 3/2 < p <= 2, Re(alpha) > (3-d)/2, d >= 3.

## Our Verified Contribution

1. **Universal Wang-Nie Threshold Monotonicity ((3-d)/2 < 0 for d>=4) & Exponent-Window Positivity (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Parameter Window 3/2 < p <= 2 & Threshold Audit (Python `0/0/0`, `aa655dbcca5bd328`):** exact-Q/integer verification.
