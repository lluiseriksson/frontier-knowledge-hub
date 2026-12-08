# Difference Carleson Measures on Hardy Spaces (`arXiv:2612.11486`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of difference Carleson embeddings $\Delta_\mu f(z,w) = f(z) - f(w)$ from $H^p$ to $L^p(\mu)$ (arXiv:2612.11486):

- Exact $\mathbb{Q}$ verification of the difference embedding operator norm ratios, boundary marginal domination $\eta_\partial(E) \le 2 A m(E)$, and normalized kernel tests.
- Exact essential-norm sandwich $\|\Delta_\mu\|_e = 1 \le \|\Delta_\mu\| \le 1 + \varepsilon$ over discrete Hardy polynomial models.

## Files
- `verify_difference_carleson_hardy_embeddings.py` — pure-stdlib zero-float Hardy difference embedding verifier.
- `lean/DifferenceCarlesonHardyEmbeddings.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
