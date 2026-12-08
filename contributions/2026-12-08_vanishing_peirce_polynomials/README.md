# On $p$-th Order Vanishing Peirce Polynomials (`arXiv:2612.11387`)

Pure-stdlib exact polynomial linearisation verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of homogeneous algebra identities $\sum \alpha_k = 0$ and $p$-th order linearisation degree drops $|\mathscr{L}_{x_i}^p(f)|_{x_i} = |f|_{x_i} - p$ (arXiv:2612.11387):

- Exact verification over free polynomial algebras of multi-linearisation $\mathscr{L}_{x_i}^p$, exact degree decrement/invariance, and zero-sum scalar coefficients on identities.

## Files
- `verify_vanishing_peirce_polynomials.py` — pure-stdlib exact Peirce linearisation verifier.
- `lean/VanishingPeircePolynomials.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
