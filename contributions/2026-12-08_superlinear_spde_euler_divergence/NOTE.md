# Notes on arXiv:2612.08506 — Moment Divergence of Euler Approximations for Superlinear SPDEs Under Smooth $Q$-Wiener Noise

- **arXiv ID:** `2612.08506`
- **Title:** *Moment Divergence of Fully Discrete Euler Approximations for Superlinear SPDEs*
- **Authors:** Zhihui Liu, Xiaoming Wu
- **Domain:** Stochastic PDE Numerics / Moment Blow-up (`math.NA`, `math.PR`)

## Core Mathematical Structure Verified

1. **Resolvent Parameters & Smoothness Optimization Constant (`const`, `k-cond`, `pk`):**
   For spectral Galerkin dimension $N \ge m$, Dirichlet Laplacian eigenvalues $\lambda_k > 0$, step size $\tau \in (0, 1)$, and superlinear dissipative exponent $q > 1$ (`\xi f(\xi) \le L_2 - L_3|\xi|^{q+1}`), define:
   $$\gamma_q = \frac{1}{2} + \frac{1}{q-1} > \frac{1}{2}, \qquad s_{N,\tau} = (1 + \tau\lambda_N)^{-1} \in (0, 1), \qquad C_{\widehat{\beta}} = \sup_{x > 0} x^{1 - \widehat{\beta}}(1 + x)^{-2}.$$
   Setting $\widehat{\beta} = \min(\beta, 1) \in [0, 1]$, calculus yields unique exact rational maximizer $x_* = \frac{1-\widehat{\beta}}{1+\widehat{\beta}}$ (`= 0` boundary at $\widehat{\beta}=1$, where $C_1 = 1$, and exact closed value $C_{\widehat{\beta}} = \frac{(1-\widehat{\beta})^{1-\widehat{\beta}}(1+\widehat{\beta})^{1+\widehat{\beta}}}{4}$ for $0 < \widehat{\beta} < 1$, attaining $C_0 = \frac{1}{4}$ at $\widehat{\beta}=0$).

2. **Doubly-Exponential Moment Divergence Floor (`thm-main`, `moment-bound`):**
   Regardless of how smooth the covariance operator $Q$ is (even trace class or non-diagonal), as long as noise excites at least one Laplacian eigenmode inside $V_N$, choosing threshold $K^2 > C_{\widehat{\beta}} \lambda_1^{\widehat{\beta}-\beta} \|(-A)^{(\beta-1)/2}\|_{\mathcal{L}_2^0}^2$ sets $p_K \in (0, 1)$ and produces the doubly-exponential discrete recursion blow-up:
   $$\mathbb{E}\|X_M^N\|^p \ge C_1 M^{\gamma_q + \frac{p}{q-1}} \exp(-C_2 M^{2\gamma_q})\, p_K^{M-1} \, 2^{p q^{M-1}} \xrightarrow[M\to\infty]{} \infty,$$
   since $q > 1$ makes $\log(2^{p q^{M-1}}) = p (\ln 2) q^{M-1}$ dominate $O(M^{2\gamma_q} + M)$ in finite time $T = M\tau$.

## Verification Artifacts

- **Zero-float exact-Q verifier:** `verify_superlinear_spde_euler_divergence.py` (`python -W error`, pure `fractions.Fraction`, `CERT_SHA256` certified).
- **Zero-import Lean 4.36.0 library:** `lean/SuperlinearSpdeEulerDivergence.lean` (`20` constructive `Init`-only theorems in `namespace SuperlinearSpdeEulerDivergence`, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
