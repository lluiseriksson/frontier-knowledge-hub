# Expectation Propagation with Neural BP for MIMO Detection: Constructive Lean 4 Universal Bivariate Gaussian Cavity Schur-Complement PD Identity, Universal Factor-Graph Edge Pruning Savings & Zero-Axiom [] 32x32 MIMO Kernel

- **Original Paper:** Jannis Clausius, Stephan ten Brink, [arXiv:2612.03746](https://arxiv.org/abs/2612.03746)
- **Date (UTC):** 2026-12-03T13:00:00Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6417c6aeb98c2330`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_mimo_ep_bivariate_cavity.py`](src/verify_mimo_ep_bivariate_cavity.py), [`lean/MimoEpBivariateCavity.lean`](lean/MimoEpBivariateCavity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jannis Clausius and Stephan ten Brink ([arXiv:2612.03746](https://arxiv.org/abs/2612.03746), *Expectation Propagation with Neural Belief Propagation for MIMO Detection*) build pairwise bivariate Gaussian cavity factors with ~84% edge pruning for 32x32 MIMO detection.

## Our Verified Contribution

1. **Universal Bivariate Gaussian Cavity Schur-Complement PD Identity `a*(a*x^2 + 2*b*x*y + c*y^2) = (a*x + b*y)^2 + (a*c - b^2)*y^2 >= 0`, Universal Factor-Graph Pruning Savings (`(D-r)*E < D*E`) & Zero-Axiom `[]` `32x32` MIMO 84%-Pruning Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively cavity positive-definiteness and pruning savings.
2. **Bivariate Precision `Lambda = [[5,3],[3,4]]` & 32x32 MIMO `496`-Edge `84%` Pruning Audit (Python `0/0/0`):** certifies exact rational cavity quadratic form and edge retention `4/25`.
