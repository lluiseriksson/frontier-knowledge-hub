# Coalitional Rank Manipulation under Linear Social Influence: Constructive Lean 4 Universal Convex-Hull Bound, Strict Coalitional Monotonicity & Zero-Axiom [] Friedkin-Johnsen/Borda Kernel

- **Original Paper:** Shahrzad Haddadan, Cheng Xin & Jie Gao, [arXiv:2612.04355](https://arxiv.org/abs/2612.04355)
- **Date (UTC):** 2026-12-03T09:22:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4be120973f7c7c00`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_coalitional_rank_manipulation_influence.py`](src/verify_coalitional_rank_manipulation_influence.py), [`lean/CoalitionalRankManipulationInfluence.lean`](lean/CoalitionalRankManipulationInfluence.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shahrzad Haddadan, Cheng Xin, and Jie Gao ([arXiv:2612.04355](https://arxiv.org/abs/2612.04355), *Coalitional Rank Manipulation under Linear Social Influence: Complexity and Approximation*) study promoting target items via influencer coalitions under linear social influence dynamics.

## Our Verified Contribution

1. **Universal Linear-Influence Convex-Hull Bound, Universal Strict Coalitional Boost Monotonicity & Zero-Axiom `[]` Friedkin-Johnsen/Borda Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively that nonnegative stochastic influence preserves `[lo, hi]` bounds and strictly increases target opinions under positive influencer weight, and certifies exact 2-node `(I+L)^{-1}` and Borda score conservation with zero axioms.
2. **Exact 4-Node Friedkin-Johnsen M-Matrix Inverse `(I+L)^{-1}`, Strict Coalition Monotonicity & Borda Audit (Python `0/0/0`):** verifies row/column stochasticity, strict positivity of all entries, and exact total rank-score conservation.
