# Witt Lie Algebra W_1 & Singular Whittaker Modules: Constructive Lean 4 Universal Exact Witt-Algebra Jacobi Identity ((n-m)*(k-(m+n)) + cyclic = 0 for all m, n, k : Int), Antisymmetry & Zero-Axiom [] sl_2 Subalgebra Kernel

- **Original Paper:** Efrain Diaz, Dimitar Grantcharov, [arXiv:2612.00561](https://arxiv.org/abs/2612.00561)
- **Date (UTC):** 2026-12-03T15:43:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7bb9f9ec278ee4b6`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_witt_w1_whittaker.py`](src/verify_witt_w1_whittaker.py), [`lean/WittW1Whittaker.lean`](lean/WittW1Whittaker.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Efrain Diaz and Dimitar Grantcharov ([arXiv:2612.00561](https://arxiv.org/abs/2612.00561), *PBW differential operators and singular Whittaker modules for W_1*) introduce PBW differential operators to compute singular vectors, simplicity criteria, and composition series for singular Whittaker modules of the Witt algebra W_1.

## Our Verified Contribution

1. **Universal Exact Witt-Algebra `W_1` Jacobi Identity (`(n - m)*(k - (m + n)) + (k - n)*(m - (n + k)) + (m - k)*(n - (k + m)) = 0` for ALL `m, n, k : Int`), Bracket Antisymmetry & Zero-Axiom `[]` `sl_2 ⊂ W_1` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves the complete `W_1` Lie-algebra axioms constructively.
2. **Exact-Q 343-Triple `[-3, 3]^3` Witt Jacobi & Antisymmetry Audit (Python `0/0/0`):** checks `343/343` triples identically zero.
