# Finite Differences and Total Nonnegativity of Polynomial Translation (`arXiv:2612.11561`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of complete monotonicity and total nonnegativity for translated polynomials `f(x + s)` (arXiv:2612.11561):

- Exact finite-difference positivity `(-1)^m Delta^m u_k(s) >= 0` and backward binomial inversion `a_k = (C(n,k)/s^k) (-1)^{n-k} Delta^{n-k} v_k`.
- Sharp comparison thresholds `s^{l-k} >= C(n,l)/C(n,k)` and exact support-based minor positivity criteria `det U[I,J] > 0 iff i_a <= sigma_{r-p+a}`.

## Files
- `verify_finite_differences_polynomial_translation.py` — pure-stdlib zero-float verifier.
- `lean/FiniteDifferencesPolynomialTranslation.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
