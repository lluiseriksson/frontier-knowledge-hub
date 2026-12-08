# Trees with Benefits: Stochastic Hop-Constrained Ramsey-Type Embeddings (`arXiv:2612.11460`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of stochastic hop-constrained Ramsey-type tree embeddings (arXiv:2612.11460):

- Exact $\mathbb{Q}$ verification of HST ultrametric inequalities $d_U(x,z) \le \max(d_U(x,y), d_U(y,z))$, hop-stretch dominance $d_G^{(\beta h)}(u,v) \le d_X(f(u),f(v))$, and expected distortion bounds over explicit tree distributions.
- Exact verification of the Rabinovich–Raz girth lower bound $g/4 - 3/2$ when $\chi(H) < \chi(G)$ across high-girth graphs.

## Files
- `verify_stochastic_hop_constrained_ramsey_trees.py` — pure-stdlib zero-float HST & hop-stretch verifier.
- `lean/StochasticHopConstrainedRamseyTrees.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
