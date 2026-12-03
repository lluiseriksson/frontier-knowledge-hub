# Classification in Equilibrium (Optimal Decision Rules): Constructive Lean 4 Universal Interval-Partition & Binding-Quota Bound (m <= k -> m' <= k + 1), Right-Tailed Threshold Monotonicity & Zero-Axiom [] k=2 Kernel

- **Original Paper:** Elizabeth Maggie Penn, John W. Patty, [arXiv:2612.00375](https://arxiv.org/abs/2612.00375)
- **Date (UTC):** 2026-12-03T15:43:23Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3c1a24a7ddfdb11c`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_classif_equilibrium_rules.py`](src/verify_classif_equilibrium_rules.py), [`lean/ClassifEquilibriumRules.lean`](lean/ClassifEquilibriumRules.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Elizabeth Maggie Penn and John W. Patty ([arXiv:2612.00375](https://arxiv.org/abs/2612.00375), *Classification in Equilibrium: Structure of Optimal Decision Rules*) show optimal deterministic equilibrium classifiers use at most k intervals for k behaviors, with a binding quota adding at most one cut (<= k + 1), and reduce to right-tailed thresholds under common-knowledge compliance costs.

## Our Verified Contribution

1. **Universal Penn--Patty Quota Interval Bound (`m <= k ∧ m' <= m + 1 -> m' <= k + 1`), Universal Right-Tailed Threshold Monotonicity & Zero-Axiom `[]` `k = 2` (`<= 2` / `<= 3`) Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** certifies exact partition bounds and threshold monotonicity.
2. **Exact-Q `k = 2..9` Interval-Bound & 55-Pair Threshold Audit (Python `0/0/0`):** checks `8/8` quota bounds and `55/55` monotone pairs.
