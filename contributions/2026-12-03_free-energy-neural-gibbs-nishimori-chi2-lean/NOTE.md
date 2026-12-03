# Free Energy of Single-Layer Neural Networks & Gaussian-Mixture Formula: Constructive Lean 4 Universal 2-State Pearson chi^2 Divergence Positivity, Nishimori Bayes-Optimal MMSE = 1 - t^2 & Zero-Axiom [] Fisher SNR Kernel

- **Original Paper:** Francesco Camilli, Pierluigi Contucci, Federica Gerace, Emanuele Mingione, [arXiv:2612.04281](https://arxiv.org/abs/2612.04281)
- **Date (UTC):** 2026-12-03T10:29:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`da5313daad31c8fa`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_free_energy_neural_gibbs_chi2.py`](src/verify_free_energy_neural_gibbs_chi2.py), [`lean/FreeEnergyNeuralGibbsChi2.lean`](lean/FreeEnergyNeuralGibbsChi2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Francesco Camilli, Pierluigi Contucci, Federica Gerace, and Emanuele Mingione ([arXiv:2612.04281](https://arxiv.org/abs/2612.04281), *Free energy of single-layer neural networks: General bounds beyond convexity and an exact Gaussian-mixture formula*) establish free-energy bounds beyond convexity and an exact Gaussian-mixture formula for single-layer neural networks.

## Our Verified Contribution

1. **Universal 2-State Pearson `chi^2` Divergence Nonnegativity, Universal Nishimori Bayes-Optimal Overlap & `MMSE = 1 - t^2` Identity & Zero-Axiom `[]` Fisher-Discriminant Optimal SNR Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively `q2(p1-q1)^2 + q1(p2-q2)^2 = D*(p1-q1)^2 >= 0` and exact cleared Nishimori identities `(D+a)a - (D-a)a = 2a^2` and `MMSE = 1 - t^2`.
2. **16-Pair Pearson `chi^2` Variational Divergence, 9-Level Nishimori Bayes-Optimal MMSE & Fisher SNR Audit (Python `0/0/0`):** certifies `E[x m] = E[m^2] = t^2`, `MMSE = 1 - t^2 >= 0`, and optimal linear readout `||mu||^2 = 169`.
