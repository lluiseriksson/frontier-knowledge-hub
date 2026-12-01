# Radar #37 (Sweep #34) — Exact Vertex Spectral Zeta $c_d(s)$, Catalan-Algebraic Moments, and Subdivided Metric-Graph Asymptotics (`arXiv:2611.37890v1`)

- **Date:** 2026-12-01
- **Opportunity ID:** `OPP-2026-12-01-49`
- **Contribution #:** 41 (`contributions/2026-12-01_metric-graph-vertex-spectral-zeta/`)
- **Target Paper:** Jay Jorgenson, Anders Karlsson, & Lejla Smajlović, *An evaluation of spectral zeta functions of metric graphs at any integer argument*, `arXiv:2611.37890v1` (27 Nov 2026), explicit open problem on p. 8 (Section 1.2).

## Summary of Original Results Proved & Verified

1. **Exact Closed-Form Vertex Spectral Zeta $c_d(s)$ for All $d \ge 1, s \in \mathbb{C}$:**
   Via radial/antisymmetric decomposition of the infinite $d$-star $S_d^\infty$, its unique discrete bound state $\lambda_*(d) = \frac{d^2}{d-1} > 4$ ($d \ge 3$, exact $\ell^2$-norm squared $\frac{d-1}{d-2}$), and Birman–Krein scattering phase shift $R_d(\theta)$, we obtain the global meromorphic closed form:
   $$c_d(s) = \mathbf{1}_{d \ge 3}\!\left(\frac{d^2}{d-1}\right)^{-s} - \frac{d}{4}\,4^{-s} + \frac{2-d}{2d}\,\zeta_{\mathbb{Z}}(s)\,{}_2F_1\!\left(1,\tfrac{1}{2}-s;\,1-s;\,\frac{4(d-1)}{d^2}\right) \quad (d \neq 2), \qquad c_2(s) \equiv 0.$$
   Poisson–Jensen differentiation at $s = 0$ gives $-c_d'(0) = \log d - \frac{d}{2}\log 2$, recovering JKS Theorem 2(5) ($\sum_v \log d_v - E_0\log 2$) from first principles; we also prove $c_d(0) = \frac{2-d}{4}$, $c_d(-1) = 0$, $\operatorname{Res}_{s=1/2}c_d(s) = \frac{d-2}{4\pi d}$, and $c_d(1) = \frac{d-1}{2d^2} - \frac{d}{16} < 0$ for all $d \neq 2$.

2. **Exact Catalan Generating Function & Positive Integer Polynomials $c_d(-m) = d(d-2)Q_m(d)$:**
   Under $z = t(1-t)$, the spurious pole $(dt - (d-1))$ cancels identically, giving $G_d(t(1-t)) = \frac{2-d}{4} + \frac{d(d-2)t^2(1-t)}{(1-dt)(1-2t)^2}$ and exact Lagrange coefficients $a_{m,k} = \sum_{j=0}^{m-k-2} 2^j \binom{2m-k-3-j}{m-1} \in \mathbb{Z}_{>0}$, monic ($a_{m,m-2}=1$), subleading slope $m+2$, with exact finite-mesh identity $\operatorname{tr}(\Delta_{G_k}^m) = kL\binom{2m}{m} + \sum_v c_{d_v}(-m)$ whenever $k\min_j\ell_j > m$.

3. **Exact All-$d$, All-$k$ Dipole Kirchhoff $\zeta_{D_{d,k}}(1)$ & Correction to JKS p. 8:**
   Exact Kirchhoff resistance summation proves:
   $$\zeta_{D_{d,k}}(1) = \frac{d}{6}k^2 - \frac{d-2}{3d}k - \frac{(d-1)(d^2-2)}{6d^2} + \frac{(d-1)(d-2)}{3d^2(dk - (d-2))},$$
   alongside $\zeta_{C_k}(1) = \frac{k^2}{12} - \frac{1}{12}$ and $\zeta_{P_{k+1}}(1) = \frac{k^2}{6} + \frac{k}{3}$, proving that JKS's page-8 ansatz for $\operatorname{Re}(s) > 0$ omits both the Euler-characteristic $O(k^{2s-1})$ volume shift (from $V_k = kL + \chi$) and the $+\frac{s}{12}\zeta_\Gamma(s-1)k^{2s-2}$ discrete-Laplacian dispersion term.

## Verification Artifacts
- **Verifier:** `contributions/2026-12-01_metric-graph-vertex-spectral-zeta/src/verify_metric_graph_vertex_zeta.py` — `python -W error`, AST-pure (`0` float literals, `0` float calls, `0` `/` ops), `SHA256-16: 350af1a06b634a54`, **`OVERALL: ALL PASS`**.
- **Lean 4.36.0:** `contributions/2026-12-01_metric-graph-vertex-spectral-zeta/lean/MetricGraphVertexZeta.lean` — `-DwarningAsError=true`, **15/15 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`**.
