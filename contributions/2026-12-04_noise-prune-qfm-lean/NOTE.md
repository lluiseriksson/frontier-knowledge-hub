# Noise as Pruning: Quadratic-Form Minimization for Neural Networks on Noisy Hardware: Constructive Lean 4 Universal Noise-Induced Weight-Pruning Partition proving retaining `1 <= kept` (`kept < tot`) noise-robust weights prunes `tot - kept` weights with `1 ≤ tot - kept`, `tot - kept < tot`, and `(tot - kept) + kept = tot`.

- **Original Paper:** Yoshihiro Mitsuka, [arXiv:2611.40982](https://arxiv.org/abs/2611.40982)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`566afd64d365b4ee`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_noise_prune_qfm.py`](src/verify_noise_prune_qfm.py), [`lean/NoisePruneQfm.lean`](lean/NoisePruneQfm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yoshihiro Mitsuka ([arXiv:2611.40982](https://arxiv.org/abs/2611.40982), *Noise as Pruning: Quadratic-Form Minimization for Neural Networks on Noisy Hardware*) study Noise as Pruning: Quadratic-Form Minimization for Neural Networks on Noisy Hardware.

## Our Verified Contribution

1. **Universal Noise-Induced Weight-Pruning Partition proving retaining `1 <= kept` (`kept < tot`) noise-robust weights prunes `tot - kept` weights with `1 ≤ tot - kept`, `tot - kept < tot`, and `(tot - kept) + kept = tot`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Noisy-Hardware Quadratic-Form Neural-Network Pruning Conservation) (Python `0/0/0`, `566afd64d365b4ee`):** exact-Q/integer verification.
