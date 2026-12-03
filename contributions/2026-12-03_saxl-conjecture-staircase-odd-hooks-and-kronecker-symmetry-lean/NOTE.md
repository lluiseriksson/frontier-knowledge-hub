# The Saxl Conjecture for Staircase Partitions: Constructive Lean 4 Triangular Size, Self-Conjugacy, Odd Hook Lengths & Kronecker Conjugate Symmetry

- **Original Paper:** Zachary Slonim, [arXiv:2612.02906](https://arxiv.org/abs/2612.02906)
- **Date (UTC):** 2026-12-03T03:40:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`07b4de9f52e2f78d`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_saxl_conjecture_staircase.py`](src/verify_saxl_conjecture_staircase.py), [`lean/SaxlConjectureStaircase.lean`](lean/SaxlConjectureStaircase.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zachary Slonim ([arXiv:2612.02906](https://arxiv.org/abs/2612.02906), *The Saxl conjecture*) gives a self-contained representation-theoretic exposition in the language of tabloids of the proof of the Saxl conjecture asserting that for every staircase partition `rho_m = (m, m-1, ..., 1) |- C(m+1, 2)` and every partition `lam |- C(m+1, 2)`, the Kronecker coefficient `g(rho_m, rho_m, lam)` is strictly positive.

## Our Verified Contribution

1. **Staircase Triangular Size, Self-Conjugacy, Odd Hook Lengths & Kronecker Conjugate Symmetry (Lean 4 `3/3`, `0 Classical.choice`):** Proves constructively: (a) exact triangular size `2 * |rho_m| = m*(m + 1)` for all `m`; (b) exact self-conjugacy (`i + j < m -> j + i < m`) and exact odd hook-length formula `h(i, j) = 2*(m - 1 - i - j) + 1` (`h(i, j) % 2 = 1`) for every box in `rho_m`; and (c) exact Kronecker conjugate symmetry `g(rho, rho, lam') = g(rho, rho, lam)` for ANY self-conjugate partition `rho` (`chi_rho = sgn * chi_rho`).
2. **Exact Murnaghan-Nakayama Character-Table Verification of Saxl Conjecture (`m = 1, 2, 3`, `S_1, S_3, S_6`) & `m = 1..12` Hook Audit (Python `0/0/0`):** Computes ALL Kronecker coefficients `g(rho_m, rho_m, lam)` over `S_1, S_3, S_6` via exact integer Murnaghan-Nakayama characters, confirming `g >= 1` for EVERY partition of `1, 3, 6`, conjugate symmetry, and `(f^{rho_m})^2 = sum g * f^lam`.
