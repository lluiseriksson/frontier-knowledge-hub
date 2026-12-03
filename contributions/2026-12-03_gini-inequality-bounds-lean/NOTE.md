# Bounded Gini Inequality Measures: Constructive Lean 4 Universal 3-Agent Gini Bounds 0 <= G <= 2/3, Exact Equality Characterization, Progressive Pigou-Dalton Transfer Reduction & Zero-Axiom [] Monopoly Kernel

- **Original Paper:** Lidia Ceriani, [arXiv:2612.03973](https://arxiv.org/abs/2612.03973)
- **Date (UTC):** 2026-12-03T11:43:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ec5502ff38c2ccb4`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gini_inequality_bounds.py`](src/verify_gini_inequality_bounds.py), [`lean/GiniInequalityBounds.lean`](lean/GiniInequalityBounds.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lidia Ceriani ([arXiv:2612.03973](https://arxiv.org/abs/2612.03973), *Inequality on the Circle: A Bounded Gini for All Incomes*) constructs a bounded Gini inequality index extending seamlessly across zero and negative incomes.

## Our Verified Contribution

1. **Universal 3-Agent Non-Negative Gini Bounds `0 <= 2*(x3 - x1) <= 2*(x1 + x2 + x3)` (`0 <= G <= 2/3`, vanishing iff `x1 = x2 = x3`), Universal Progressive Pigou-Dalton Transfer Reduction (`-4*t` Gini Numerator Drop) & Zero-Axiom `[]` Equality-vs-Monopoly Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively classical Gini bounds and transfer sensitivity.
2. **`n = 2..8` Monopoly Upper-Bound `G = (n-1)/n`, Scale-Invariance `G(c*x) = G(x)` & Pigou-Dalton Transfer Audit (Python `0/0/0`):** certifies exact rational Gini invariants.
