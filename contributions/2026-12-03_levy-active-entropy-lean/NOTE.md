# Probability Currents vs Irreversibility in Lévy Active Matter: Constructive Lean 4 Universal Bidirectional Non-Comparability Refutation (Refuting Both sigma_curr <= sigma_irr and sigma_irr <= sigma_curr), Excess-Housekeeping Nonnegativity & Zero-Axiom [] Kernel

- **Original Paper:** Yuanfei Huang, Jong-Min Park, [arXiv:2612.03756](https://arxiv.org/abs/2612.03756)
- **Date (UTC):** 2026-12-03T15:43:27Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e692bcb1f9fbcfcc`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_levy_active_entropy.py`](src/verify_levy_active_entropy.py), [`lean/LevyActiveEntropy.lean`](lean/LevyActiveEntropy.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yuanfei Huang and Jong-Min Park ([arXiv:2612.03756](https://arxiv.org/abs/2612.03756), *Complementary Roles of Probability Currents and Irreversibility in Lévy Active Matter*) show current-based and trajectory-irreversibility entropy productions in Lévy active matter obey generalized excess-housekeeping decompositions with no universal ordering between them.

## Our Verified Contribution

1. **Universal Bidirectional Non-Comparability Refutation (`sigCurr A < sigIrr A ∧ sigIrr B < sigCurr B -> ¬ (∀ s, sigCurr s <= sigIrr s) ∧ ¬ (∀ s, sigIrr s <= sigCurr s)`), Universal Excess-Housekeeping Nonnegativity & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves simultaneous refutation of both universal orderings.
2. **Exact-Q 2-Regime Ordering Reversal & Excess-Housekeeping Audit (Python `0/0/0`):** checks both order reversals and additive sum.
