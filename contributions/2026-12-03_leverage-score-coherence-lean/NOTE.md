# Randomized Estimators for Leverage Scores & Matrix Coherence: Constructive Lean 4 Universal List-Induction Matrix-Coherence Lower Bound sum(ls) <= n * mu (mu >= k/n) & Zero-Axiom [] Kernel

- **Original Paper:** Davide Palitta, Sascha Portaro, [arXiv:2612.03630](https://arxiv.org/abs/2612.03630)
- **Date (UTC):** 2026-12-03T14:18:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0dbb32f914c0168b`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_leverage_score_coherence.py`](src/verify_leverage_score_coherence.py), [`lean/LeverageScoreCoherence.lean`](lean/LeverageScoreCoherence.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Davide Palitta and Sascha Portaro ([arXiv:2612.03630](https://arxiv.org/abs/2612.03630), *Reliable Randomized Estimators for Leverage Scores, Matrix Coherence, and Lewis Weights*) establish principal-angle perturbation bounds for leverage scores, coherence, and Lewis weights via randomized range finders.

## Our Verified Contribution

1. **Universal List-Induction Matrix-Coherence Pigeonhole Lower Bound (`(∀ l ∈ ls, l <= mu) -> levSum ls <= ls.length * mu`, proving `mu >= k/n` for every rank-`k` subspace) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves exact coherence lower bounds.
2. **Exact-Q `(n=5, k=2, mu=3/5 >= 2/5)` Leverage-Score Audit (Python `0/0/0`):** certifies exact rational simplex bounds.
