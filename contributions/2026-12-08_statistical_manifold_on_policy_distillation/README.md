# Not All Teachers Are Reachable: A Statistical Manifold View of On-Policy Distillation (`arXiv:2612.11322`)

- **Cycle:** `#1862` | **Contrib:** `#18373` | **Domain:** `cs.LG` (Machine Learning & Information Geometry)
- **Paper:** *Not All Teachers Are Reachable: A Statistical Manifold View of On-Policy Distillation*, `arXiv:2612.11322`
- **Python Verifier:** [`verify_statistical_manifold_on_policy_distillation.py`](./verify_statistical_manifold_on_policy_distillation.py) (`python -W error`, exact rational arithmetic)
- **Lean 4.36.0 Module:** [`lean/StatisticalManifoldOnPolicyDistillation.lean`](./lean/StatisticalManifoldOnPolicyDistillation.lean) (`20/20` constructive `Init`-only theorems, `-DwarningAsError=true`)

## Key Mathematical Structure Verified
1. **Exponential Mixture Departure Bound (`Prop. departure`):** Along the geometric/linear student-teacher interpolation $p_\lambda$ between endpoints with divergence $K = \mathrm{KL}(p_0 \| p_1)$ and probability floor $p_{\min} > 0$, manifold projection error satisfies
   $$\mathrm{dist}(p_\lambda, \mathcal{M}) \le C\,\lambda |1 - \lambda|\,K, \qquad C = B + \frac{2}{p_{\min}^2}.$$
2. **Fisher/Score Curvature Coefficient (`Prop. ct`):** For all $\lambda \ge 0$, curvature remainder satisfies $|c_t(\lambda)| \le \frac{\lambda |1 - \lambda|}{p_{\min}^2} K$, with small-$K$ asymptotic expansion $c_t(\lambda) = \lambda(\lambda - 1) K + O(K^{3/2})$.
3. **Interpolation Symmetry & Endpoint Exactness:** Verified exact zero-departure at $\lambda \in \{0, 1\}$, strict interior sign flip of $\lambda(\lambda - 1) < 0$ on $(0, 1)$ vs $> 0$ for extrapolation $\lambda > 1$, and exact discrete simplex probability conservation $\sum_i p_\lambda(i) = 1$.
