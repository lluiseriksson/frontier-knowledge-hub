# Oracle Inequalities for Honest Trees & Honest Forests: Constructive Lean 4 Universal CART ANOVA Between-Leaf Impurity Reduction Identity, Universal Bagging Variance Bound Var(Forest) <= Var(Tree) & Zero-Axiom [] Split Kernel

- **Original Paper:** Linxi Liu, Shi Qu, [arXiv:2612.02974](https://arxiv.org/abs/2612.02974)
- **Date (UTC):** 2026-12-03T12:59:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`166b4604c581cf90`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_honest_trees_anova_splitting.py`](src/verify_honest_trees_anova_splitting.py), [`lean/HonestTreesAnovaSplitting.lean`](lean/HonestTreesAnovaSplitting.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Linxi Liu and Shi Qu ([arXiv:2612.02974](https://arxiv.org/abs/2612.02974), *Oracle inequalities for honest trees and honest forests and the implications for pruning*) prove empirical risk bounds and oracle inequalities for high-dimensional honest trees and forests.

## Our Verified Contribution

1. **Universal CART Binary-Split ANOVA Between-Leaf Impurity Reduction Identity `p_L (m_L - m)^2 + p_R (m_R - m)^2 = p_L p_R (m_L - m_R)^2 >= 0`, Universal Honest-Forest Bagging Variance Contraction `rho + (1 - rho)/B <= 1` & Zero-Axiom `[]` Split/16-Tree Forest Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact variance reduction of both tree splitting and forest averaging.
2. **CART Split ANOVA Gain (`6`) & `B = 1..16` Bagging Variance-Ratio Monotone Decay (`1 -> 19/64`) Audit (Python `0/0/0`):** certifies exact regression-forest variance identities.
