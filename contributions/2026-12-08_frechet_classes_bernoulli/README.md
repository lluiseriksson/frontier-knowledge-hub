# Fréchet Classes of High-Dimensional Bernoulli Distributions (`arXiv:2612.11479`)

Pure-stdlib exact rational Gaussian-elimination verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of extreme-PMF rank characterizations in Bernoulli Fréchet polytopes (arXiv:2612.11479):

- Exact verification over $\mathbb{Q}$ of $\dim\ker((H_p)_S) = 1 \iff \mathrm{rank}((H_p)_S) = |S| - 1 \iff \mathrm{rank}(\widetilde H_S) = |S|$ for comonotonic extreme points across $d = 2, 3, 4$.
- Verification of unique rational weight recovery and non-extremality of full-support distributions.

## Files
- `verify_frechet_classes_bernoulli.py` — pure-stdlib zero-float RREF & polytope verifier.
- `lean/FrechetClassesBernoulli.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
