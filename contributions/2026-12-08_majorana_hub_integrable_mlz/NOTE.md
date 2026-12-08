# Cycle #1456 — Integrable Multitime Landau–Zener Hamiltonians of Majorana Fermions

- **Source:** [arXiv:2612.07973](https://arxiv.org/abs/2612.07973) (`cond-mat.stat-mech` / `math-ph`, `Majorana_Hub_Models.tex`)
- **Authors:** Bhavay Tyagi (LANL / Univ. Houston), Nikolai A. Sinitsyn (LANL)
- **Domain:** Quantum Integrability / Majorana Clifford Algebras & Multitime Landau–Zener Systems

## Core Exact Theorems Verified
1. **Clifford Bilinear Algebra (Eq. 2–5):** With $2N+2$ Majorana operators $\{\eta_a, \eta_b\} = 2\delta_{ab}$ ($c_0, \gamma_0$ hub + $2N$ site Majoranas), the Hermitian bilinears satisfy $A_j^2 = \beta_j^2 I$, $D_j^2 = D_0^2 = I$, $V_j^2 = \beta_j^{-2} I$, $D_j D_0 = A_j V_j$, and $D_0 V_j = -\beta_j^{-2} A_j D_j$.
2. **Parity Superselection:** Every $H_\mu(\boldsymbol{\tau})$ is purely quadratic/even in Majorana bilinears and commutes with total fermion parity $X = D_0 \prod_{j=1}^N A_j$ ($X^2 = \prod_{j=1}^N \beta_j^2 I$), splitting the Hilbert space of dimension $2^{N+1}$ into two invariant $2^N$-dimensional parity sectors.
3. **Generating Polynomial $K(z, w)$ Cancellation (Eq. 9–12):** For $E(z) = \prod_{j=1}^N (1 + A_j z)$, $E(z)E(-z) = \prod_{j=1}^N (1 - \beta_j^2 z^2)$, so $z + w$ divides $E(z)E(w) - \prod_{j=1}^N (1 + \beta_j^2 z w)$, making $K(z,w)$ a symmetric bivariate polynomial ($K_{rs} = K_{sr}$, $K_{00} = e_1(A)$).
4. **Central Reflection Factorization (Eq. 22):** Under sign-flip $r_j(A_j) = -A_j$, $r_j(D_0) = -D_0$,
   $$r_j K(z,w) - K(z,w) = -2 A_j E_j(z) E_j(w),$$
   yielding symmetric triple product $[K(z,w), P(u)] = 2 \sum_j g_j A_j D_j E_j(z)E_j(w)E_j(u)$ and $[K(z,w), W] = [P(z), F(w)]$.
5. **Integrability for Arbitrary $N \ge 2$:** Antisymmetric pairing $D_j D_k = -D_k D_j$ and $V_k A_k = -A_k V_k$ cancel all commutator terms in $[P(z),P(w)] = 0$, $[P_{d_\mu}, W] = 0$, $[F_{d_\mu},-W]+[P_{d_\mu},S]=0$, implying $[H_\mu(\boldsymbol{\tau}), H_\nu(\boldsymbol{\tau})] = 0$ and curvature-free multitime evolution $\partial_{\tau_\nu} H_\mu = \partial_{\tau_\mu} H_\nu$.
