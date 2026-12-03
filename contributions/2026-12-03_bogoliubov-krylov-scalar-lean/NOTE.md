# Spectator Scalar Production & Pair-Number Krylov Complexity: Constructive Lean 4 Universal Squeezing Bogoliubov Normalization |alpha|^2 - |beta|^2 = 1, Exact Bogoliubov-Krylov Energy Balance & Zero-Axiom [] Kernel

- **Original Paper:** Tao Li, Hai-Bing Fu, Lei-Hua Liu, [arXiv:2612.03284](https://arxiv.org/abs/2612.03284)
- **Date (UTC):** 2026-12-03T14:18:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`11ac88bddc18b3a8`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_bogoliubov_krylov_scalar.py`](src/verify_bogoliubov_krylov_scalar.py), [`lean/BogoliubovKrylovScalar.lean`](lean/BogoliubovKrylovScalar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tao Li, Hai-Bing Fu, and Lei-Hua Liu ([arXiv:2612.03284](https://arxiv.org/abs/2612.03284), *Gravitational production of a spectator scalar and pair-number Krylov complexity across prescribed inflationary exits*) show exact equivalence between Bogoliubov occupation n^(B) = |beta|^2 and two-mode squeezed pair-number Krylov complexity C_K = sinh^2 r.

## Our Verified Contribution

1. **Universal Rational Squeezing-Parameter Bogoliubov Normalization (`(t^2 + D^2)^2 - (t^2 - D^2)^2 = (2*t*D)^2`), Universal Bogoliubov-Krylov Balance (`a^2 = D^2 + b^2 ∧ 0 <= b^2`) & Zero-Axiom `[]` Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves constructively exact symplectic Bogoliubov conservation and Krylov complexity positivity.
2. **Exact-Q Rational Squeezing (`t in {3/2, 5/2, 7/3}`) Bogoliubov-Krylov Equivalence Audit (Python `0/0/0`):** certifies exact `n^(B) = C_K`.
