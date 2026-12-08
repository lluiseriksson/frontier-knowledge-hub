# The Structure of Low Degree Boolean Functions on Grassmann Graphs (`arXiv:2612.11396`)

Pure-stdlib exact integer/q-binomial verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of Gaussian binomial divisibility on Grassmann schemes $J_q(n,k)$, Kiermaier–Mannaert–Wassermann bounds, and Boolean degree-$1$ weight thresholds (arXiv:2612.11396):

- Exact $\mathbb{Z}/\mathbb{Q}$ verification of Gaussian binomial identities $\binom{n}{k}_q$, KMW divisibility $\gcd(\binom{n}{k}_q, \dots, \binom{n-d}{k-d}_q) \mid \mathbb{E}[f]\binom{n}{k}_q$ on $J_q(n,k)$, and canonical dictator subspaces.

## Files
- `verify_low_degree_boolean_grassmann_graphs.py` — pure-stdlib zero-float Grassmann Boolean verifier.
- `lean/LowDegreeBooleanGrassmannGraphs.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
