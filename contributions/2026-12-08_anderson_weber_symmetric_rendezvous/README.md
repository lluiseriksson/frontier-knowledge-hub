# Anderson–Weber Is Not Asymptotically Optimal for Symmetric Rendezvous on Complete Graphs (`arXiv:2612.11388`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of complement-product bounds $C(z) = 1 - \frac{1-e^{-z}}{z}$, $K(z) = \min(e^{-z}, 1 - z/2)$, and rational lower certificates beating Anderson–Weber on complete graphs (arXiv:2612.11388):

- Exact $\mathbb{Q}$ Taylor-bracketed verification of $\prod_i(1-p_i) - (1-z) \ge (z-s) C(z)$, $\prod_i(1-p_i) \ge (1-s) K(z)$, and coincidence $C(1) = K(1) = e^{-1}$.

## Files
- `verify_anderson_weber_symmetric_rendezvous.py` — pure-stdlib zero-float rendezvous inequality verifier.
- `lean/AndersonWeberSymmetricRendezvous.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
