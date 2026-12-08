# Model-Aware Rate–Distortion Benchmarks for Task-Oriented Source Coding (`arXiv:2612.11365`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of Gibbs posterior tilt channels $q_U(k\mid U) \propto r_U(k) 2^{\lambda \eta_k(W)}$ and active posterior contrast laws (arXiv:2612.11365):

- Exact $\mathbb{Q}$ verification of dyadic Gibbs operating points, partition normalization $\sum_k q_U(k \mid U) = 1$, and exact base-2 log contrast identities $\lambda(\eta_k - \eta_\ell) = \log_2 \frac{q_U(k) r_U(\ell)}{q_U(\ell) r_U(k)}$.

## Files
- `verify_model_aware_rate_distortion.py` — pure-stdlib zero-float Gibbs tilt & rate-distortion verifier.
- `lean/ModelAwareRateDistortion.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
