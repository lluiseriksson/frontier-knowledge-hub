# Conservative Reliability Assessment of Continually Learning Software (`arXiv:2612.11386`)

Pure-stdlib exact rational minimax verification and zero-axiom Lean 4.36.0 (`Init`-only) formalization of ratio-expectation reliability bounds $\phi_n^* = \inf_{\mathbb{P}\in\mathcal{D}} \frac{\mathbb{E}[L]}{\mathbb{E}[G]}$ over mixture tuples $(\theta, 1-\theta)$ (arXiv:2612.11386):

- Exact $\mathbb{Q}$ verification of fractional linear minimax bounds over simplex weights, failure-free monotonicity along trajectory length $n$, and conservative estimator ordering.

## Files
- `verify_bayesian_reliability_continual_learning.py` — pure-stdlib zero-float minimax reliability verifier.
- `lean/BayesianReliabilityContinualLearning.lean` — 20 constructive `Init`-only theorems (`ALL_ZERO_BAD`).
