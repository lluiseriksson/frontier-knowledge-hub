# Sweep #6711 — Noise as Pruning: Quadratic-Form Minimization for Neural Networks on Noisy Hardware: Constructive Lean 4 Universal Noise-Induced Weight-Pruning Partition proving retaining `1 <= kept` (`kept < tot`) noise-robust weights prunes `tot - kept` weights with `1 ≤ tot - kept`, `tot - kept < tot`, and `(tot - kept) + kept = tot`. (`arXiv:2611.40982`)

- **Date (UTC):** 2026-12-05T10:15:11Z
- **Original author(s):** Yoshihiro Mitsuka ([arXiv:2611.40982](https://arxiv.org/abs/2611.40982))
- **Contribution:** `contributions/2026-12-04_noise-prune-qfm-lean` (#6450)
- **Verification:** Python `0/0/0` (`566afd64d365b4ee`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Noise-Induced Weight-Pruning Partition proving retaining `1 <= kept` (`kept < tot`) noise-robust weights prunes `tot - kept` weights with `1 ≤ tot - kept`, `tot - kept < tot`, and `(tot - kept) + kept = tot`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Noisy-Hardware Quadratic-Form Neural-Network Pruning Conservation) (`0/0/0`):** exact arithmetic audit (`566afd64d365b4ee`).
