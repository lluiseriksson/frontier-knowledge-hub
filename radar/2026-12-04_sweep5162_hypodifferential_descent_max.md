# Sweep #5162 — Hypodifferential Descent for Strongly Convex Max-Functions (`arXiv:2612.06278`, Cycle #351)

- **Date:** 2026-12-04
- **Paper:** *Hypodifferential Descent for Strongly Convex Max-Functions: Constant Stepsize, Two-Phase Rates, and Metric Scaling*, `arXiv:2612.06278` (`math.OC`)
- **Contribution:** [#5016 — `contributions/2026-12-04_hypodifferential_descent_max/NOTE.md`](../contributions/2026-12-04_hypodifferential_descent_max/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-04-5187` | **Lemma ID:** `LEM-2026-12-04-333315711`
- **Verification:** **CLEAN PASS** — Pure-stdlib zero-float exact rational Fraction verifier covering value-spread bounds, two-phase rates, 1D tightness, purely rational Scaled HDD Gram-matrix dynamics, Remark 2 c1(rho) optimization, and Algorithm 1 stopping accuracy (SHA-256 `62d800548c938321edd67760e28de71abbe5624c3bbaf369ec9c2d166cbbfc97`) + 20-theorem zero-dep constructive Lean 4.36.0 proof (`-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`).

## Key Findings & Results Verified
- **Value-Spread & Chebyshev Equivalence (`Lemma 1`, `Corollary 1`, `Sec 7.3`)**: Exact rational checks of $M = f(x^0) - \min_i f_i^* \le M_0$ ($1689/40 < 2669/8$ anisotropic; exact equality $M = M_0 = 27329/8640$ for isotropic Regularized Chebyshev quadratics).
- **Two-Phase Convergence & 1D Tightness (`Lemma 3`, `Theorem 1`, `Proposition 1`)**: Verified piecewise and smooth lower bounds on $\varphi(t)$ across 75 tests, Phase-1/Phase-2 recurrences, and 57 exact KKT grid checks on $f(x) = |x| + \frac{1}{2}x^2$ confirming $O(1/k)$ lower bound.
- **Metric-Scaled HDD & Remark 2 Optimization (`Lemma 4`, `Theorem 2`, `Remark 2`, `Algorithm 1`)**: Proved Scaled HDD depends purely rationally on $\mu_k^2 = 3m/(2\Delta_k)$, collapses 1D constant-Hessian two-piece kinks in 1 step ($\mu^2|\bar{a}_k|x = g_k$), contracts $<2/3$ per step on unequal-curvature $\max(2x+2x^2,-x+x^2/2)$, and verified $c_1(\rho)$ monotonicity across 34 rational points plus Algorithm 1 stopping tolerance $\varepsilon + \varepsilon^2/(2m) = \eta$.
