# Notes on arXiv:2612.07276 — Optimal Killing and Quasi-Stationarity for Exceptional Hermite Diffusions

- **arXiv ID:** `2612.07276`
- **Title:** *Optimal Killing and Quasi-Stationarity for Exceptional Hermite Diffusions*
- **Author:** Manuel Dom\'inguez de la Iglesia
- **Domain:** Stochastic Diffusions / Orthogonal Polynomials / Quasi-Stationary Distributions (`math.PR`, `math.CA`)

## Core Mathematical Structure Verified

1. **Christoffel--Darboux Kernel & Jacobi Rayleigh Quotient (`thm:extrema`, `eq:rayleigh`, `eq:Kder`):**
   For exceptional Hermite polynomials indexed by $F = \{\ell, \ell+1\}$ ($\ell \ge 1$) with Wronskian $\Omega_\ell(x) = 2^{\ell+1}\ell! K_\ell(x,x)$ and orthonormal Hermite vector $\bm{p}(x) = (p_0(x),\dots,p_\ell(x))^T$, the zeroth-order operator potential is the exact Rayleigh quotient:
   $$h_{0,\ell}(x) = 4\ell - 8\frac{\bm{p}^T(x) J_\ell^2 \bm{p}(x)}{\bm{p}^T(x)\bm{p}(x)},$$
   where every weighted quadratic form term $p_j(x)^2 = H_j(x)^2/(2^j j!)$ and $(J_\ell^2)_{j,j-2} p_j(x)p_{j-2}(x) = H_j(x)H_{j-2}(x)/(2^j (j-2)!)$ reduces purely to exact $\mathbb{Q}[x]$ polynomials with strictly positive denominator $\sum_{j=0}^\ell H_j(x)^2/(2^j j!) > 0$.

2. **Exact Extrema, $\ell = 1$ Degeneration, and Optimal Killing Shift (`eq:minmax`):**
   Since the spectrum of $J_\ell^2$ consists of the squared roots of $H_{\ell+1}$, Rayleigh--Ritz implies:
   $$4\ell - 8\xi_{\ell+1}^2 \le h_{0,\ell}(x) \le 4\ell - 8\eta_{\ell+1}^2.$$
   For $\ell = 1$, $J_1^2 = \frac{1}{2} I_2$ and $H_2(x) = 4x^2 - 2$ has roots $\pm\frac{1}{\sqrt{2}}$, yielding $h_{0,1}(x) \equiv 0$ identically for every $x \in \mathbb{R}$. For $\ell = 2$ and $\ell = 4$, our rational Rayleigh expansion matches the explicit closed-form rational expressions of Figure `fig:h0examples` identically at every rational sample point.

3. **Infinite Quasi-Stationary Family & Absorption Spectrum (`thm:qsd`, `eq:beta-interval`):**
   For $\ell \ge 2$, the absorption rates supporting quasi-stationary distributions form the half-open interval $(-m_\ell, \alpha_\ell] = (8\xi_{\ell+1}^2 - 4\ell,\, 8\xi_{\ell+1}^2 - 4]$ of exact width $\alpha_\ell - (-m_\ell) = 4(\ell - 1)$, with shifted spectral parameter $\lambda = (\alpha_\ell - \beta)/2 \in (0, 2(\ell - 1))$ and unique symmetric QSD at $\theta = \frac{1}{2}$.

## Verification Artifacts

- **Zero-float exact-Q verifier:** `verify_exceptional_hermite_killing_qsd.py` (`python -W error`, pure `fractions.Fraction`, `CERT_SHA256` certified).
- **Zero-import Lean 4.36.0 library:** `lean/ExceptionalHermiteKillingQsd.lean` (`20` constructive `Init`-only theorems in `namespace ExceptionalHermiteKillingQsd`, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
