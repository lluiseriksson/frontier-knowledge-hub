# Equal Budgets Across Tiers in School Choice: Constructive Lean 4 Universal 3-Tier Abel-Summation First-Order Stochastic Dominance Theorem, Cumulative Tier-Budget Invariance & Zero-Axiom [] FOSD Kernel

- **Original Paper:** Siwei Chen, Pengbo Wang, [arXiv:2612.03607](https://arxiv.org/abs/2612.03607)
- **Date (UTC):** 2026-12-03T12:59:54Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f2ef6a6a396af137`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_equal_budgets_school_tiers.py`](src/verify_equal_budgets_school_tiers.py), [`lean/EqualBudgetsSchoolTiers.lean`](lean/EqualBudgetsSchoolTiers.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Siwei Chen and Pengbo Wang ([arXiv:2612.03607](https://arxiv.org/abs/2612.03607), *Equal budgets across tiers*) design fair tiered school-choice lotteries guaranteeing equal tier-budget cumulative chances across families.

## Our Verified Contribution

1. **Universal 3-Tier First-Order Stochastic Dominance via Exact Abel Summation by Parts (`E_p[u] - E_q[u] = (P1-Q1)(u1-u2) + (P2-Q2)(u2-u3) >= 0`), Universal Equal-Tier-Budget Cumulative Invariance & Zero-Axiom `[]` School-Tier FOSD Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively why cutoff dominance guarantees higher expected utility for every monotone utility.
2. **3-Tier Equal-Budget Lottery Conservation `(1/2, 1/3, 1/6)` & Abel-Summation Expected-Utility Dominance Audit (Python `0/0/0`):** certifies exact rational lottery dominance.
