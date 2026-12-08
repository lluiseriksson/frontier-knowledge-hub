# Reflective Hyperbolic Lattices of Rank 3 Over Z[sqrt(3)] (`arXiv:2612.11508`)

Pure-stdlib exact $\mathbb{Z}[\sqrt{3}]$ algebraic integer verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of Mark's method without norm-$-1$ units (arXiv:2612.11508):

- Proof modulo $3$ that $N(a + b\sqrt{3}) = a^2 - 3b^2 \neq -1$ for all $a, b \in \mathbb{Z}$, fundamental unit $\varepsilon = 2 + \sqrt{3}$ ($N(\varepsilon) = 1$), and ramification $(1 + \sqrt{3})^2 = 2\varepsilon$.
- Modulo-$12$ splitting and narrow-principality classification ($p \equiv 1 \pmod{12}$ vs $p \equiv 11 \pmod{12}$) plus $(u)(v) = (4\mu^2)$ factorization.

## Files
- `verify_reflective_hyperbolic_lattices_zsqrt3.py` — pure-stdlib exact $\mathbb{Z}[\sqrt{3}]$ verifier.
- `lean/ReflectiveHyperbolicLatticesZsqrt3.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
