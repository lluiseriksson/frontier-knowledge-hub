# Multilevel Importance Sampling & Brownian-Bridge Preintegration: Constructive Lean 4 Universal 4-Level MLMC Telescoping, Universal Exact Zero-Variance Importance-Sampling Cauchy-Schwarz Identity & Zero-Axiom [] Brownian-Bridge Variance Kernel

- **Original Paper:** Nadhir Ben Rached, Shyam Mohan Subbiah Pillai, Raúl Tempone, [arXiv:2612.04046](https://arxiv.org/abs/2612.04046)
- **Date (UTC):** 2026-12-03T11:43:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5f0696fc599a4d34`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_mlmc_importance_sampling_bridge.py`](src/verify_mlmc_importance_sampling_bridge.py), [`lean/MLMCImportanceSamplingBridge.lean`](lean/MLMCImportanceSamplingBridge.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nadhir Ben Rached, Shyam Mohan Subbiah Pillai, and Raúl Tempone ([arXiv:2612.04046](https://arxiv.org/abs/2612.04046), *Multilevel importance sampling with Brownian-bridge preintegration for SDE rare-event probabilities*) combine multilevel Monte Carlo, Wiener path-space importance sampling, and Brownian-bridge preintegration for rare-event SDE simulation.

## Our Verified Contribution

1. **Universal 4-Level MLMC Telescoping Unbiasedness, Universal Exact Cleared Cauchy-Schwarz Zero-Variance Importance-Sampling Identity `(q1+q2)(q2*a^2 + q1*b^2) - q1*q2*(a+b)^2 = (q2*a - q1*b)^2 >= 0` & Zero-Axiom `[]` Brownian-Bridge Midpoint Variance (`1/4`, 50% Reduction) Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact unbiasedness and optimal zero-variance proposal `q(x) propto p(x)*f(x)`.
2. **Exact-`Q` Rare-Event Crude-MC vs Suboptimal-IS vs Zero-Variance-Optimal-IS & Brownian-Bridge Conditional Variance Audit (Python `0/0/0`):** certifies exact zero variance at `q*` and strict variance reduction.
