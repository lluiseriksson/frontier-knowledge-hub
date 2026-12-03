# Stability in Receding Horizon Linear-Quadratic Games: Constructive Lean 4 Universal Scalar DARE Recursion Positivity, Closed-Loop Spectral Contraction (-D < A < D -> A^2 < D^2) & Zero-Axiom [] Exact DARE Fixed-Point Kernel

- **Original Paper:** Giulio Salizzoni, Sophie Hall, Benita Nortmann, Maryam Kamgarpour, [arXiv:2612.03437](https://arxiv.org/abs/2612.03437)
- **Date (UTC):** 2026-12-03T14:18:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`527aea07b83a9c98`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_receding_horizon_lq_game.py`](src/verify_receding_horizon_lq_game.py), [`lean/RecedingHorizonLqGame.lean`](lean/RecedingHorizonLqGame.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Giulio Salizzoni, Sophie Hall, Benita Nortmann, and Maryam Kamgarpour ([arXiv:2612.03437](https://arxiv.org/abs/2612.03437), *Stability and Equilibrium Selection in Receding Horizon Linear-Quadratic Games*) analyze Riccati convergence and exponential stabilization in receding-horizon LQ games.

## Our Verified Contribution

1. **Universal Scalar DARE Positivity (`Q > 0, R > 0, P >= 0 -> 0 < Q*(R + P) + A^2*P`), Universal Closed-Loop Contraction (`-D < A < D -> A^2 < D^2`) & Zero-Axiom `[]` Exact DARE Fixed-Point Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively Riccati positivity and feedback stabilization.
2. **Exact-Q DARE Fixed Point (`A = 3/2, Q = 1/2, P* = 2 -> K_cl = 1/2 < 1`) Audit (Python `0/0/0`):** certifies exact stabilizing equilibrium.
