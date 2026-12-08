# Geodesic Confinement and Variational Limits of Riemannian Penalty Metrics (`arXiv:2612.11372`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of Riemannian penalty metrics $g_f = g + df \otimes df$, squared graph distances $d_{g_f}(x,y)^2 \ge d_g(x,y)^2 + |f(x)-f(y)|^2$, and geodesic avoidance gaps (arXiv:2612.11372):

- Exact $\mathbb{Q}$ verification of Euclidean-lifted path-length lower bounds on $G(f) \subset M \times \mathbb{R}$, squared-distance additivity, and Lipschitz obstacle avoidance barriers.

## Files
- `verify_geodesic_confinement_penalty_metrics.py` — pure-stdlib zero-float Riemannian penalty metric verifier.
- `lean/GeodesicConfinementPenaltyMetrics.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
