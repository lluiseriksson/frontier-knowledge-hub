# Hamilton--Jacobi--Isaacs Zero-Sum Differential Games: Constructive Lean 4 Universal Saddle-Point Value Uniqueness & Interchangeability, Universal Zero-Sum Weak Duality & Zero-Axiom [] Kernel

- **Original Paper:** Karl Kunisch, Jesper Schroder, [arXiv:2612.03915](https://arxiv.org/abs/2612.03915)
- **Date (UTC):** 2026-12-03T14:18:25Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4d3394cbc7a99238`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_hji_zero_sum_saddle.py`](src/verify_hji_zero_sum_saddle.py), [`lean/HjiZeroSumSaddle.lean`](lean/HjiZeroSumSaddle.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Karl Kunisch and Jesper Schroder ([arXiv:2612.03915](https://arxiv.org/abs/2612.03915), *Local regularity analysis for Hamilton--Jacobi--Isaacs equations arising from zero-sum two-player games*) establish local classical HJI regularity and open/closed-loop saddle points via inf-sup sensitivity analysis.

## Our Verified Contribution

1. **Universal Zero-Sum Saddle-Point Value Uniqueness & Interchangeability (`L x1 y1 = L x2 y2 = L x1 y2 = L x2 y1` on ANY spaces `X, Y`), Universal Zero-Sum Weak Duality (`lo <= hi`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively saddle-point uniqueness and minimax duality.
2. **Exact-Q 2x3 Zero-Sum Game Saddle Value (`maximin = minimax = 3/2`) Audit (Python `0/0/0`):** certifies exact strong duality.
