# Notes on arXiv:2612.07346 — Integro-Differential AKNS, $\sigma$-Painlev\'e IV, and Merola-Ragnisco-Tu Lattice for Finite-Temperature GUE & Directed Polymers

- **arXiv ID:** `2612.07346`
- **Title:** *Integro-differential integrable equations for random matrices and directed polymers*
- **Authors:** Thomas Bothner, Mattia Cafasso, Amari Jaconelli, Sofia Tarricone
- **Domain:** Integrable Systems / Random Matrix Theory / Directed Polymers (`math-ph`, `math.PR`)

## Core Mathematical Structure Verified

1. **Finite-$n$ GUE Contour-Kernel Reduction & Christoffel-Darboux Sum (`eq:IntroKernel`, `a10`):**
   Taking symbol $W(\lambda) = \lambda^n$ and $\mathrm{d}\sigma = \delta_0$ isolates the finite-rank kernel via the algebraic geometric identity:
   $$\frac{\lambda^n}{\zeta^n(\lambda - \zeta)} - \frac{1}{\lambda - \zeta} = \sum_{k=0}^{n-1} \lambda^k \zeta^{-k-1},$$
   which reduces the contour integral to the exact finite-$n$ GUE reproducing Hermite kernel $K_n(u, v) = \sum_{k=0}^{n-1} \psi_k(u)\psi_k(v)$, whose polynomial factor satisfies the exact Christoffel-Darboux identity $\sum_{k=0}^{n-1} \frac{H_k(x)H_k(y)}{2^k k!} = \frac{H_n(x)H_{n-1}(y) - H_{n-1}(x)H_n(y)}{2^n(n-1)!(x-y)}$.

2. **Integro-Differential AKNS System & Trace-Class Fredholm Logarithmic Derivative (`theomain:1`):**
   For general weight $W$ and smooth CDF $w(x) = \int_{-\infty}^x \mathrm{d}\sigma(t)$, the second logarithmic derivative of the Fredholm determinant $D_{\sigma,W}(s, \tau, z)$ satisfies:
   $$\partial_s^2 \ln D_{\sigma,W}(s, \tau, z) = -\int_{-\infty}^\infty u(t) v(t)\,\mathrm{d}\sigma(t),$$
   coupled to the nonlocal AKNS system $\partial_\tau u(x) = -\tfrac{1}{2}\partial_s^2 u(x) + u(x)\int uv\,\mathrm{d}\sigma$ and $\partial_\tau v(y) = \tfrac{1}{2}\partial_s^2 v(y) - v(y)\int uv\,\mathrm{d}\sigma$.

3. **Integro-Differential $\sigma$-Painlev\'e IV & Classical Jimbo-Miwa-Okamoto Degeneration (`theomain:2`, `remclassicPIV`, `theomain:3`):**
   Setting $W_n(\lambda) = \lambda^n$, $\alpha_n = \int u_n v_n\,\mathrm{d}\sigma = -\partial_s \rho_n$, $\beta_n = \int q_n u_n\,\mathrm{d}\sigma$, $\gamma_n = \int p_n v_n\,\mathrm{d}\sigma$, the logarithmic derivative $\rho_n = \partial_s \ln D_{\sigma, W_n}$ obeys:
   $$\left(\int_{-\infty}^{\infty} v_n(t)(s + t) u_n(t)\,\mathrm{d}\sigma(t) + \rho_n\right)^2 - \left(\tau \partial_s^2 \rho_n\right)^2 = 4 \beta_n \gamma_n.$$
   Under $\mathrm{d}\sigma = \delta_0$, $p_n(0)q_n(0) = -\tau(n + \tau \partial_s \rho_n)\partial_s\rho_n$ yields $\beta_n \gamma_n = \tau(\partial_s\rho_n)^2(n + \tau \partial_s \rho_n)$ and recovers Jimbo-Miwa-Okamoto $\sigma$-Painlev\'e IV (`eq:PIV`): $(\rho_n'')^2 + 4(\rho_n')^2(\rho_n' + n/\tau) - \frac{1}{\tau^2}(s\rho_n' - \rho_n)^2 = 0$. Across $n$, $(u_n, v_n)$ obey the integro-differential Merola-Ragnisco-Tu lattice `eq:theo3a`–`eq:theo3b`.

## Verification Artifacts

- **Zero-float exact-Q verifier:** `verify_ftgue_integro_diff_akns_piv.py` (`python -W error`, pure `fractions.Fraction`, `CERT_SHA256` certified).
- **Zero-import Lean 4.36.0 library:** `lean/FtgueIntegroDiffAknsPiv.lean` (`20` constructive `Init`-only theorems in `namespace FtgueIntegroDiffAknsPiv`, `0 sorry`, `0 Classical.choice`, `0 Quot.sound`).
