# Exact Sampling Thresholds for Scalar Linear Systems with Brownian Feedback (`arXiv:2612.11448`)

Pure-stdlib exact rational verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of Kummer confluent hypergeometric identities, Gaussian fractional moments, and maximal feedback envelopes (arXiv:2612.11448):

- Exact $\mathbb{Q}[\xi]$ verification of Kummer's ODE $\xi M'' + (c-\xi)M' - a M = 0$, shift derivative $\partial_\xi M(a;c;\xi) = \frac{a}{c}M(a+1;c+1;\xi)$, and Kummer transformation $M(a;c;\xi) = e^\xi M(c-a;c;-\xi)$ truncated through degree $N = 12$.

## Files
- `verify_exact_sampling_brownian_feedback.py` — pure-stdlib zero-float Kummer & feedback verifier.
- `lean/ExactSamplingBrownianFeedback.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
