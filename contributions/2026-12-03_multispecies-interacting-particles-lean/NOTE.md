# Likelihood-Based Inference for Multi-Species Stochastic Interacting Particle Systems: Constructive Lean 4 Universal Pairwise Momentum Conservation, Universal Quadratic Drift MLE Optimality & Zero-Axiom [] MLE Kernel

- **Original Paper:** Oliver Nash, Grigorios A. Pavliotis, Nikolas Kantas, [arXiv:2612.03975](https://arxiv.org/abs/2612.03975)
- **Date (UTC):** 2026-12-03T12:59:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`41a90758c3ee97de`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_multispecies_interacting_particles.py`](src/verify_multispecies_interacting_particles.py), [`lean/MultispeciesInteractingParticles.lean`](lean/MultispeciesInteractingParticles.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Oliver Nash, Grigorios A. Pavliotis, and Nikolas Kantas ([arXiv:2612.03975](https://arxiv.org/abs/2612.03975), *Likelihood-based Inference for Multi-species Stochastic Interacting Particle Systems*) develop maximum-likelihood drift parameter estimation for multi-species McKean-Vlasov interacting particle systems.

## Our Verified Contribution

1. **Universal Multi-Species Pairwise Action-Reaction Momentum Conservation (`F_ij + F_ji = 0 -> sum F_tot = 0`), Universal Quadratic Log-Likelihood Drift MLE Optimality `A*(B*th - A*th^2/2)` Completing-the-Square Bound & Zero-Axiom `[]` Multi-Species MLE & Energy Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact momentum conservation and global MLE concavity.
2. **2-Species Interacting Particle Trajectory, Exact Drift MLE & Quadratic Log-Likelihood Gap Audit (Python `0/0/0`):** certifies exact rational parameter recovery.
