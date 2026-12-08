# A Stability Frontier for Implicit Riemannian SGD in Hyperbolic Space (arXiv:2612.08072)

- **Source:** Marios Papamichalis, Regina Ruane, *A Stability Frontier for Implicit Riemannian SGD in Hyperbolic Space* ([arXiv:2612.08072](https://arxiv.org/abs/2612.08072))
- **Python verifier:** [verify_riemannian_sgd_hyperbolic_stability_frontier.py](verify_riemannian_sgd_hyperbolic_stability_frontier.py) (pure stdlib, zero floats)
- **Lean 4.36.0 module:** [RiemannianSgdHyperbolicStabilityFrontier.lean](lean/RiemannianSgdHyperbolicStabilityFrontier.lean) (20 Init-only theorems, `ALL_ZERO_BAD` axioms)

## Mathematical Summary

1. Exact second-order incremental proximal drift (`prop:order`): proves attraction-last reverses to inward radial drift for equal weights below $p_0^{\mathrm{crit}}(k) = \frac{(k-1)(k+3)}{2k^2-k-3}$ ($1$ at $k=3$, $117/187$ at $k=10$, $2597/4947$ at $k=50$), strictly above $1/2$ for all $k \ge 3$, while attraction-first always drifts outward.
2. Common-shift invariance (`prop:flat`) explaining why radius alone fails to stabilize softmax ranking loss.
3. Conditional invariant ball confinement (`thm:invariant`): $s \le \min\{\gamma(1-p_0), S_\gamma\}$ with logarithmic growth $R_0 + 2\log(1+\gamma\Omega) + 2c$.
