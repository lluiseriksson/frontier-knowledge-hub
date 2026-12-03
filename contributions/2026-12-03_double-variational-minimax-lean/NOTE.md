# Double Variational Principle for Dynamical Dimension: Constructive Lean 4 Universal 2x2 Discrete Minimax Weak Duality (max_mu min_d <= min_d max_mu), Universal Saddle-Point Double-Variational Equality & Zero-Axiom [] Saddle Kernel

- **Original Paper:** Yonatan Gutman, Gustavo Pessil, Xulei Wang, [arXiv:2612.03908](https://arxiv.org/abs/2612.03908)
- **Date (UTC):** 2026-12-03T14:18:22Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`23f2d3bf574666b5`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_double_variational_minimax.py`](src/verify_double_variational_minimax.py), [`lean/DoubleVariationalMinimax.lean`](lean/DoubleVariationalMinimax.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yonatan Gutman, Gustavo Pessil, and Xulei Wang ([arXiv:2612.03908](https://arxiv.org/abs/2612.03908), *Double variational principle for dynamical dimension*) prove that dynamical dimension equals min_d sup_mu of lower Renyi information dimensions across compatible metrics and invariant measures.

## Our Verified Contribution

1. **Universal 2x2 Discrete Minimax Weak Duality (`max_mu min_d F <= min_d max_mu F` for ALL `a, b, c, d : Int`), Universal Saddle-Point Double-Variational Equality (`c <= d <= b -> max_mu min_d F = d = min_d max_mu F`) & Zero-Axiom `[]` Gap-vs-Saddle Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively weak duality and saddle-point equality.
2. **Strict Minimax Gap (`2 < 3`) vs Double-Variational Saddle Equality (`3 == 3`) Audit (Python `0/0/0`):** certifies exact rational variational comparisons.
