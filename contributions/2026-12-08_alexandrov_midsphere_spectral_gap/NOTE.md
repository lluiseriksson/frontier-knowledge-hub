# arXiv:2612.09205 — Canonical Midsphere Realizations, Packing Distortion, and Spectral Geometry of Polyhedral Graphs

- **Author:** P. Suárez-Serrato
- **arXiv:** `2612.09205`
- **Contribution ID:** `2026-12-08_alexandrov_midsphere_spectral_gap`

## Formalized Results
Exact zero-float rational/algebraic verification and 20 constructive `Init`-only zero-axiom Lean 4.36.0 theorems covering:
1. Exact triangle $P_1$ finite-element mass-lumping & cotangent Dirichlet stiffness identities (`lem:triangle-fem-identities`, `eq:mass-lumping-identity`, `eq:simplex-exact-stiffness`) over explicit 3D rational triangles.
2. Exact Eulerian combinatorics & explicit algebraic canonical midsphere realization (`thm:canonical-midsphere-ring-circumradius`) for $q$-gonal bipyramids $B_q$, stacked triangular antiprisms $A_L$ over $\mathbb Q(\sqrt{2}, \sqrt{3})$ (`eq:antiprism-deg-var`), subdivided octahedra $H_n$ ($4n^2+2$ vertices, $12n^2$ edges), and antiprism-tentacle triangulations $H_{n,s}$.
3. Exact Fibonacci Ring Lemma transfer ratio and conformal-modulus vs diameter bounds for $\log \tau(G)$ (`thm:combinatorial-log-tau`), plus Diaconis–Stroock crossover threshold $\tau \ll \Delta^{1/3}$ (`rem:diaconis-stroock-comparison`).
4. Exact random-walk Rayleigh variance sum $\sum \deg(v) f(v)^2 = \frac{3}{2}(L - 1)(L^2 - L + 2)$ confirming $\gamma(K_{\mathrm{RW}}(A_L)) \le 4/(L^2 - L + 2) = \Theta(N_V^{-2})$ despite bounded degree $\delta_{\max} = 6$.
