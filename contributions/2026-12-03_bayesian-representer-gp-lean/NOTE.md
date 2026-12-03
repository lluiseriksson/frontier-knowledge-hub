# The Bayesian Representer Theorem and its Characterization: Constructive Lean 4 ALL 3/3 Zero-Axiom [] Universal Posterior-Mean Span Inclusion, Orthogonal Variance Additivity & GP Biconditional

- **Original Paper:** Jaeyong Lee, Kyeongwon Lee, Jeunghun Oh, Seongmin Kim, [arXiv:2612.00717](https://arxiv.org/abs/2612.00717)
- **Date (UTC):** 2026-12-03T17:03:41Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`76260f0c38d5e00d`), Lean 4.36.0 `3/3` (**ALL `3/3` axiom-free `[]`**)
- **Files:** [`src/verify_bayesian_representer_gp.py`](src/verify_bayesian_representer_gp.py), [`lean/BayesianRepresenterGp.lean`](lean/BayesianRepresenterGp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jaeyong Lee, Kyeongwon Lee, Jeunghun Oh, Seongmin Kim ([arXiv:2612.00717](https://arxiv.org/abs/2612.00717), *The Bayesian Representer Theorem and its Characterization*) prove posterior factorization into a data-updated finite kernel span plus an unchanged prior residual, showing this property characterizes Gaussian processes.

## Our Verified Contribution

1. **ALL 3/3 Zero-Axiom [] Universal Posterior-Mean Span Inclusion, Orthogonal Variance Additivity & GP Biconditional (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q 2x2 Gram Orthogonal Decomposition & Residual Variance Audit (Python `0/0/0`, `76260f0c38d5e00d`):** exact-Q/integer verification.
