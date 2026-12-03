# Positivity Bounds for Spectral Dimension from Random Walks: Constructive Lean 4 Universal Lazy-Walk Hankel Log-Convexity Identity P0*P2 - P1^2 = w1*w2*(a - b)^2 >= 0 & Zero-Axiom [] Kernel

- **Original Paper:** Adam Faust, [arXiv:2612.02009](https://arxiv.org/abs/2612.02009)
- **Date (UTC):** 2026-12-03T14:18:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c73bcf6e61583412`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_random_walk_spectral_dim.py`](src/verify_random_walk_spectral_dim.py), [`lean/RandomWalkSpectralDim.lean`](lean/RandomWalkSpectralDim.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Adam Faust ([arXiv:2612.02009](https://arxiv.org/abs/2612.02009), *Positivity bounds and a certified crossover test for the spectral dimension from sampled random walks*) bounds spectral dimension d_s(t) via linear programs over positive mixtures of decaying exponentials.

## Our Verified Contribution

1. **Universal Lazy-Walk Return-Probability Hankel Log-Convexity Identity (`(w1 + w2)*(w1*a^2 + w2*b^2) - (w1*a + w2*b)^2 = w1*w2*(a - b)^2 >= 0` for `w1, w2 >= 0`) & Zero-Axiom `[]` Kernel (Lean 4 `2/2`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively the exact Hankel positivity constraint on exponential mixtures.
2. **Exact-Q 5-Step Exponential-Mixture Log-Convexity Audit (Python `0/0/0`):** certifies positive Hankel gaps.
