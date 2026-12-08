# Sublinear Thin-Film Rupture Asymptotics (`arXiv:2612.11577`)

Pure-stdlib exact rational exponent verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of finite-time thin-film rupture exponents in the sublinear power-law regime `0 < n < 1` (arXiv:2612.11577):

- Exact algebraic factorization of the regime crossover `(3 - 2n)(1 - n) - 2n = (2n - 1)(n - 3)` at the critical threshold `n = 1/2`.
- Exact positivity and subleading exponent separation `4 - 2n > 2`, parabolic spatial profile bounds, and RG contraction rates `kappa` and `alpha = 2(1 - n)/5`.

## Files
- `verify_thin_film_rupture_sublinear.py` — pure-stdlib zero-float rational exponent verifier.
- `lean/ThinFilmRuptureSublinear.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
