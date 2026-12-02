# Sweep #361 — Prefix-Conditioned Boltzmann Generators: Exact Midpoint Optimality, Kish rESS Box-Volume Unbiasedness & Exponential Individual-Slice Dominance in Tg-SW2* (`arXiv:2611.38317`)

- **Date (UTC):** 2026-12-02T17:16:26Z
- **Original author(s):** Niklas Rindtorff & Alexander Tong (AITHYRA) ([source](https://arxiv.org/abs/2611.38317))
- **Contribution:** `contributions/2026-12-02_prefix-conditioned-boltzmann-generators-midpoint-optimality-ress-and-tg-sw2-dominance` (#343)
- **Verification:** Python `0/0/0` (`7c009d06ce0fa3a1`), Lean 4.36.0 `5/5` (`0 Classical.choice`, `1` axiom-free)
- **Key verified results:**
  - **Exact Midpoint Optimality & Factor-2 Uniform Reconstruction Penalty (`midpoint_vs_uniform_exact_factor2_and_minimality`):** proves constructively over all zero-mean symmetric reconstruction kernels of variance `sigma^2 in [0, Delta^2/12]` that midpoint (`sigma^2 = 0`) uniquely minimizes leading canonical energy bias at `(beta*Delta^2/24)*E_p[||nabla U||^2]`, while uniform reconstruction incurs exactly `2x` the bias.
  - **Exact Kish `rESS` Cauchy-Schwarz Defect & Box-Volume Unbiasedness (`kish_ress_cauchy_schwarz_defect_identity`):** certifies `N sum w_i^2 - (sum w_i)^2 = sum_{i<j}(w_i - w_j)^2 >= 0` and exact `BAR` overlap ceiling `O_BAR = min(n_A, n_B)/(n_A + n_B) <= 1/2` (equality iff `n_A = n_B`).
  - **Exponential Individual-Slice Dominance Theorem for `Tg-SW2*` (`sliced_torus_individual_dominance_all_even_d`):** proves by universal Lean 4 induction that `(2m - 1)*2^{m+2} < 3^{m+2}` for EVERY `m >= 1` (`d = 2m >= 2`): under Rindtorff & Tong's dimension-dependent weights `(1 + ||k||^2)^{-(d/2+2)}`, individual-angle slices strictly outweigh ALL `d(d-1)` pairwise slices combined (`> 79%` at `d = 16`, `> 99.4%` at `d = 40`), exponentially degenerating `Tg-SW2*` to a 1D marginal torsion metric at large `d`!
