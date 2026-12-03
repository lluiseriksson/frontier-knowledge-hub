# Leave-Window-Out: Optimal Variance and Estimation Rates for Markovian Missing Mass: Constructive Lean 4 Universal Leave-Window-Out Effective Sample Reduction & Variance Scaling Monotonicity

- **Original Paper:** Maciej Skorski, [arXiv:2612.00443](https://arxiv.org/abs/2612.00443)
- **Date (UTC):** 2026-12-03T17:03:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e101ab3978ed5cab`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_markov_missing_mass.py`](src/verify_markov_missing_mass.py), [`lean/MarkovMissingMass.lean`](lean/MarkovMissingMass.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Maciej Skorski ([arXiv:2612.00443](https://arxiv.org/abs/2612.00443), *Leave-Window-Out: Optimal Variance and Estimation Rates for Markovian Missing Mass*) prove alphabet-independent O(1/n) variance bounds and optimal leave-window-out estimation rates for stationary missing mass of uniformly mixing Markov chains.

## Our Verified Contribution

1. **Universal Leave-Window-Out Effective Sample Reduction & Variance Scaling Monotonicity (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Stationary Missing-Mass & Window-Gap Variance Audit (Python `0/0/0`, `e101ab3978ed5cab`):** exact-Q/integer verification.
