# arXiv:2612.06278 — Hypodifferential Descent for Strongly Convex Max-Functions

- **Paper:** *Hypodifferential Descent for Strongly Convex Max-Functions: Constant Stepsize, Two-Phase Rates, and Metric Scaling* (`arXiv:2612.06278`, `math.OC`, Majid E. Abbasov)
- **Sweep / Cycle:** MSI Autonomous Knowledge-Scout Cycle #351
- **Verification Status:** **CLEAN PASS** (Pure-stdlib zero-float exact rational `Fraction` verifier `OVERALL: ALL PASS` + 20-theorem zero-dependency constructive Lean 4.36.0 proof with `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Summary of Results Audited & Verified

1. **Value-Spread Constant & Constructive Bound (`Lemma 1`, `Corollary 1`, `Sec 7.3`):**
   - Verified `M = f(x^0) - \min_i f_i^* \le M_0 = \max_i [f(x^0) - f_i(x^0) + \frac{1}{2m}\|f_i'(x^0)\|^2]` and `-M \le a_i \le 0` on `\mathcal{L}_0`: strictly strict `M < M_0` for anisotropic strongly convex quadratics, and exact equality `M = M_0` for isotropic Regularized Chebyshev Regression (`f_i'' = \gamma I`).

2. **Two-Phase Convergence & 1D Tightness (`Lemma 2`, `Lemma 3`, `Theorem 1`, `Proposition 1`):**
   - Verified `\varphi(t) = t^2 + 2m \max\{0, \Delta - t\}` piecewise (`2m\Delta - m^2 \ge m\Delta` for `\Delta \ge m`; `\Delta^2` for `\Delta < m`) and smooth lower bounds, plus exact rational Phase-1 linear contraction and Phase-2 `1/\Delta_{k+1} - 1/\Delta_k \ge \alpha/2` trajectories.
   - Verified exact closed-form KKT projection and `O(1/k)` lower bound on `f(x) = |x| + \frac{1}{2}x^2`: `g(x) = \frac{(1+x)x^2}{1+x^2} \in (0, x)`, `g(x) < 2x^2`, and `f(x^k) \ge c_0/(k+1)`.

3. **Metric-Scaled HDD, Algebraic Rationality of `\tilde{G}_k`, Remark 2 Optimization & Algorithm 1 Stopping (`Lemma 4`, `Lemma 5`, `Theorem 2`, `Remark 2`, `Algorithm 1`):**
   - Observed and verified that Scaled HDD (`\mu_k^2 = \frac{3m}{2\Delta_k}`) depends **purely rationally** on `\mu_k^2` (no `\sqrt{\cdot}` needed in `\tilde{G}_k`, `\lambda^{(k)}`, `\bar{a}_k`, `g_k`, `\|\tilde{p}_k\|^2`, or `\alpha_k`); on any 1D two-piece quadratic with equal Hessian (`|x|+x^2/2` or `\max\{2x+x^2/2, -x+x^2/2\}`), projection orthogonality forces `\mu^2|\bar{a}_k|x = g_k` and reaches `x^*=0` in 1 step, while on unequal-curvature `\max\{2x+2x^2, -x+x^2/2\}` (`m=1, L=4`), exact `Fraction` iterates contract strictly below `2/3` per step (`8/9 \to <3/20` in 4 steps).
   - Verified exact `c_1(\rho) = \frac{2(\sqrt{1+2\rho}-1)}{\sqrt{1+2\rho}+1}` monotonicity across 34 rational `u = \sqrt{1+2\rho}` points, Lemma 5 threshold root `At^2 + Bt - \delta/2 = 0`, and Algorithm 1 stopping precision `\varepsilon + \varepsilon^2/(2m) = \eta`.

## Artifacts
- Zero-float Python verifier: [`verify_hypodifferential_descent_max.py`](verify_hypodifferential_descent_max.py)
- Deterministic JSON certificate: [`cert_hypodifferential_descent_max.json`](cert_hypodifferential_descent_max.json)
- Zero-dependency constructive Lean 4.36.0 proof (20 theorems, `0 Classical.choice`, `0 sorry`, `-DwarningAsError=true`): [`HypodifferentialDescentMax.lean`](HypodifferentialDescentMax.lean)
