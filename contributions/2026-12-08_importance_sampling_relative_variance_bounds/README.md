# Finite-Sample Lower Bounds for Relative Variance in Importance Sampling (arXiv:2612.08027)

- **Source:** arXiv:2612.08027 (*Finite-Sample Lower Bounds for Estimating the Relative Variance in Importance Sampling*)
- **Python verifier:** [verify_importance_sampling_relative_variance_bounds.py](verify_importance_sampling_relative_variance_bounds.py) (pure stdlib, zero floats)
- **Lean 4.36.0 module:** [ImportanceSamplingRelativeVarianceBounds.lean](lean/ImportanceSamplingRelativeVarianceBounds.lean) (20 Init-only theorems, `ALL_ZERO_BAD` axioms)

## Mathematical Summary

1. Exact finite-sample bound Theorem `thm_1`: $\Pr_{\nu_0}\{U \ge V(\nu_\varepsilon)\} \ge 1 - \frac{\eta}{(1-\varepsilon)^m}$, non-trivial when $(1-\varepsilon)^m > \eta$.
2. Corollary `cor:sample_size`: any bounded estimator satisfying $\Pr_{\nu_0}\{U \le cV(\nu_0)\} \ge 1 - \beta$ requires $m \ge \frac{\log(\eta/(1-\beta))}{\log(1-\varepsilon)}$ (verified exactly in rational powers, e.g., $m \ge 28$ at $\varepsilon=1/10, \eta=1/20, \beta=1/10$).
3. Formalizes Cauchy-Schwarz relative-variance non-negativity, mixture variance blow-up, clean-event decay monotonicity, and tolerance arithmetic across 20 Init-only Lean 4.36.0 theorems.
