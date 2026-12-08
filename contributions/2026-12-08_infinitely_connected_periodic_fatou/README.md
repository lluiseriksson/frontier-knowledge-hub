# Infinitely Connected Periodic Fatou Components (`arXiv:2612.11500`)

Pure-stdlib exact rational interval verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of periodic infinitely connected Fatou components for $f_\lambda(z) = (e^{z^2} + z + \lambda)^{-1}$ (arXiv:2612.11500):

- Exact $\mathbb{Q}$ Taylor-bracketed interval verification of strict monotonicity on $(0,\infty)$, unique positive fixed point $x_\lambda$, and $2$-cycle ordering $0 < a_\lambda < x_\lambda < b_\lambda$.
- Exact rational enclosure of the $3$-periodic attracting domain for $\lambda = -1.92$ and Baker omitted value (BOV) trichotomy combinatorics.

## Files
- `verify_infinitely_connected_periodic_fatou.py` — pure-stdlib zero-float interval-enclosed Fatou verifier.
- `lean/InfinitelyConnectedPeriodicFatou.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
