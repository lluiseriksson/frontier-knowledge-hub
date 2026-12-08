# On the Exchange Principle for Semirings (`arXiv:2612.11527`)

Pure-stdlib exact finite semiring/lattice verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of join-semilattice semirings $S_\vee(L)$ and prime ideal characterizations (arXiv:2612.11527):

- Verification of associativity, commutativity, and distributivity of $S_\vee(L)$ on finite chains and lifted $M_3$ lattices with join-irreducible top $1 \neq 0$.
- Explicit counterexamples proving pentagon $N_5$ breaks modularity and diamond $M_3$ is modular yet non-distributive.

## Files
- `verify_exchange_principle_semirings.py` — pure-stdlib exact semiring & lattice verifier.
- `lean/ExchangePrincipleSemirings.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
