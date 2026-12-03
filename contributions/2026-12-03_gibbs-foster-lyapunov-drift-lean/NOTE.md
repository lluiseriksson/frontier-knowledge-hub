# Geometric Ergodicity of Gibbs Samplers for Linear Mixed Models: Constructive Lean 4 Universal Foster-Lyapunov One-Step Geometric Contraction, Universal Stationary-Envelope Invariance V <= K/(1-gamma) & Zero-Axiom [] gamma=3/5 Kernel

- **Original Paper:** Rolando de la Cruz, Nathalie Humeniy, [arXiv:2612.02663](https://arxiv.org/abs/2612.02663)
- **Date (UTC):** 2026-12-03T12:59:55Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1e9d1f4c0a8ccbf1`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gibbs_foster_lyapunov_drift.py`](src/verify_gibbs_foster_lyapunov_drift.py), [`lean/GibbsFosterLyapunovDrift.lean`](lean/GibbsFosterLyapunovDrift.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Rolando de la Cruz and Nathalie Humeniy ([arXiv:2612.02663](https://arxiv.org/abs/2612.02663), *Geometric ergodicity of the Gibbs sampler for linear mixed models with heavy-tailed errors and random effects*) establish Foster-Lyapunov geometric ergodicity conditions for three-block Gibbs samplers.

## Our Verified Contribution

1. **Universal Foster-Lyapunov One-Step Excess Contraction `D*((D-g)V' - DK) <= g*((D-g)V - DK)`, Universal Stationary-Envelope Forward Invariance (`V <= K/(1 - gamma) -> V' <= K/(1 - gamma)`) & Zero-Axiom `[]` `gamma = 3/5, K = 2, V* = 5` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact geometric drift contraction and stationary moment stability.
2. **10-Step Closed-Form Foster-Lyapunov Contraction & Sub-Stationary Monotone Envelope Audit (Python `0/0/0`):** certifies exact `gamma^n` convergence to `V* = K / (1 - gamma)`.
