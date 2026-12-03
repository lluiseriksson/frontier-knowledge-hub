# Fold Design for Cross-Fitting on Networks (Balanced Max-Cut): Constructive Lean 4 Universal Affine Plug-In Variance vs Balanced Max-Cut Equivalence (V(S1) <= V(S2) <-> cut(S2) <= cut(S1)) & Zero-Axiom [] 6-Cycle Kernel

- **Original Paper:** Ilia Gradina, [arXiv:2612.01764](https://arxiv.org/abs/2612.01764)
- **Date (UTC):** 2026-12-03T15:43:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ede9dfe00bce521c`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_crossfit_balanced_maxcut.py`](src/verify_crossfit_balanced_maxcut.py), [`lean/CrossfitBalancedMaxcut.lean`](lean/CrossfitBalancedMaxcut.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Ilia Gradina ([arXiv:2612.01764](https://arxiv.org/abs/2612.01764), *Fold Design for Cross-Fitting on Networks and Panels*) proves that under network interference, fold-mean cross-fitting plug-in variance is affine with positive slope in same-fold covariance mass, so the variance-minimizing fold design is a balanced maximum cut rather than a neighbour-keeping minimum cut.

## Our Verified Contribution

1. **Universal Affine Plug-In Variance vs Balanced Max-Cut Equivalence (`same_i + cross_i = total, slope > 0 -> (v0 + slope*same1 <= v0 + slope*same2 <-> cross2 <= cross1)`) & Zero-Axiom `[]` 6-Cycle Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact optimality equivalence.
2. **Exact-Q 6-Cycle `C_6` Alternating Max-Cut (`cut=6`) vs Neighbour Split (`cut=2`) Audit (Python `0/0/0`):** verifies lower plug-in variance under max-cut.
