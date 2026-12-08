# Counting D_4 Quartic Polynomials (`arXiv:2612.11480`)

Pure-stdlib exact integer verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of ternary quadratic form encodings of quartic polynomials and Desnanot–Jacobi resolvents (arXiv:2612.11480):

- Exact Desnanot–Jacobi / Dodgson identity `(x^2 - 4ae)(b^2 - 4ay) - (xb - 2ad)^2 = 2a det M_F` over $\mathbb{Z}$.
- Explicit verification of the two non-injective decomposable ternary forms for $f(X) = (X^2 + 1)(X^2 + 4)$ and all three resolvent-root forms for split integer quartics.

## Files
- `verify_counting_d4_quartic_polynomials.py` — pure-stdlib zero-float Desnanot–Jacobi verifier.
- `lean/CountingD4QuarticPolynomials.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
