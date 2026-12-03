# Narayana–Catalan Multiplicity Theorem, 2-Term Schur Inclusion–Exclusion, and Exact Threshold Critical Betti Polynomials for Complete Multipartite Binomial Edge Ideals (`arXiv:2612.03473`)

- **Target paper:** Zexin Wang, Dancheng Lu, and Hong Wang, *"Stabilization at Minimum Depth for Noetherian Graded Families of Ideals"*, `arXiv:2612.03473` (`math.AC`).
- **Verifier:** [`verify_multipartite_betti_narayana.py`](src/verify_multipartite_betti_narayana.py) (`python -W error`, pure Python stdlib, **0 floats**, `OVERALL: ALL PASS`, `209 ms`, SHA-256 `170adfcdb02fffea7167e21b0a31ff745497acf30a3af9b3084101432db386cd`).
- **Lean 4.36.0 formalization:** [`MultipartiteBettiNarayana.lean`](lean/MultipartiteBettiNarayana.lean) (**20/20 theorems**, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

---

## Summary of Original Results

Wang, Lu, and Wang proved that for any complete $r$-partite graph $G = K_{n_1, \dots, n_r}$ ($r \ge 3$, $N = \sum_{k=1}^r n_k$, $s$ nonsingleton parts), the critical module $M_G = \Ext^4_{\RR_G}(\FF_G, \RR_G) \cong D_G(-2)$ is a shifted rank-1 reflexive fractional ideal of the $(2N - 3)$-dimensional normal special fiber ring $\FF_G$, proved $\dstab(J_G) = \theta(G) \le 8$ (Theorem C / Corollary 6.3), and expressed the total critical Betti number $\beta_{2N-4}(J_G^t)$ as an **exponential sum** over all multidegrees $\boldsymbol{\alpha} \in \mathcal{C}_{t-2}(G)$ (Corollary 6.4).

We collapse this exponential sum into closed-form polynomial-time formulas and uncover its exact algebraic-combinatorial geometry:

### 1. Exact Narayana–Catalan Multiplicity Theorem (via a 2D Polynomial Stokes Identity)
**Theorem A.** *For every complete $r$-partite graph $G = K_{n_1, \dots, n_r}$ ($r \ge 3$, $N = \sum n_k$), the Hilbert–Samuel multiplicity (degree) of both the special fiber ring $\FF_G$ and the critical module $M_G \cong D_G(-2)$ is given in closed form by:*
$$e(\FF_G) = e(M_G) = C_{N - 2} - \sum_{k=1}^{s} \sum_{j=1}^{n_k - 1} N(N - 2,\; j),$$
*where $C_n = \frac{1}{n+1}\binom{2n}{n} = e(\mathrm{Gr}(2, N))$ is the Catalan number and $N(n, j) = \frac{1}{n}\binom{n}{j}\binom{n}{j-1}$ is the Narayana number.*

*Proof.* By $\mathrm{GL}_N \downarrow \mathrm{GL}_m \times \mathrm{GL}_{N-m}$ Schur branching for $(d, d)$ and the 2-term inclusion–exclusion of Theorem B below, $S_2$ has degree $\le 2N - 7 < 2N - 4$, so $e(M_G) = C_{N-2} - \sum_{k=1}^s \Delta(N, n_k)$, where for $m = a + 2$, $M = N - m = b + 2$, $n = a + b = N - 4$:
$$\Delta(N, a + 2) = \frac{(2n + 4)!}{(a+1)!\,a!\,(b+1)!\,b!} \iint_{\substack{0 \le y \le x \le 1 \\ x + y \ge 1}} (x - y)^2 (xy)^a ((1 - x)(1 - y))^b \,dx\,dy.$$
Define $P(x, y) := x^a (1 - x)^{b+1} y^{a-1}(1 - y)^b P_{\mathrm{fac}}(x, y)$ and $Q(x, y) := P(y, x)$, where
$$P_{\mathrm{fac}}(x, y) = a^2 x - a(b+1)x^2 - a(a+1)y + (a+1)(b+1)y^2 + (a - b - 1)(a + b + 2)y^3 + (b + 1 - a)(a + b + 1) x y^2.$$
Direct differentiation yields the **exact 2D polynomial Stokes divergence identity**:
$$\frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y} = (a + b + 1)\big[(b+1)(b+2)\,xy - a(a+1)(1-x)(1-y)\big](x - y)^2 (xy)^{a-1}((1-x)(1-y))^b.$$
Integrating over $T = \{0 \le y \le x \le 1,\; x + y \ge 1\}$ via the Divergence Theorem: the boundary $x = 1$ vanishes ($(1 - x)^{b+1} = 0$), the boundary $y = x$ vanishes ($P(x, x) - Q(x, x) = 0$), and on $x + y = 1$ ($x \in [1/2, 1]$, outward normal $(-1, -1)$), the symmetrized factor collapses to a quadratic $P_{\mathrm{fac}}(x, 1-x) + P_{\mathrm{fac}}(1-x, x) = c_0 - c_2 x(1-x)$ satisfying $2(2n+3)c_0 - (n+1)c_2 = -(n+1)^2$. Evaluating the 1D Beta integral gives
$$\Delta(N, a + 2) - \Delta(N, a + 1) = \frac{(n+2)!\,(n+1)!}{(a+1)!\,(b+1)!\,a!\,(b+2)!} = N(N - 2,\; a + 1).$$
Finally, the reflection $(x, y) \mapsto (1 - y, 1 - x)$ gives $\Delta(N, m) + \Delta(N, N - m) = C_{N-2}$; telescoping from $m = 2$ to $m = N - 2$ gives $\Delta(N, N - 2) - \Delta(N, 2) = C_{N-2} - 2$, forcing $\Delta(N, 2) = 1 = N(N-2, 1)$ and hence $\Delta(N, m) = \sum_{j=1}^{m-1} N(N-2, j)$. $\square$

**Corollary A.1 (Positivity & Polynomial-Ring Characterization).** *For every $G = K_{n_1, \dots, n_r}$ ($r \ge 3$), $e(\FF_G) \ge 1$, with $e(\FF_G) = 1 \iff G = K_{N-2, 1, 1}$ (or $K_3$), precisely when $|E(G)| = 2N - 3 = \dim \FF_G$ so $\FF_G$ is a polynomial ring.*

### 2. Exact Polynomial-Time 2-Term Schur Inclusion–Exclusion Formula (Collapsing Corollary 6.4)
- **Redundancy of Singleton Bounds:** Every semistandard Young tableau of 2-row shape $(d, d)$ contains each entry at most $d$ times ($\alpha_i \le d$), so all $r - s$ singleton constraints $c_k(\boldsymbol{\alpha}) \le d$ in $\mathcal{C}_d(G)$ are automatically redundant.
- **2-Term Truncation ($d \ge 4$, i.e., $t \ge 6$):** Since $3(d - 1) > 2d$ for $d \ge 4$, at most **two** nonsingleton parts can simultaneously violate $c_k(\boldsymbol{\alpha}) \ge d - 1$. Using $\mathrm{GL}_N \downarrow \mathrm{GL}_m \times \mathrm{GL}_{N-m}$ Schur branching $s_{(d,d)}(X, Y) = \sum_{0 \le \mu_2 \le \mu_1 \le d} s_{(\mu_1,\mu_2)}(X)\,s_{(d-\mu_2,d-\mu_1)}(Y)$ and the multiplicity-free 2-row skew Littlewood–Richardson rule, Corollary 6.4's $\binom{2d+N-1}{N-1}$-term exponential sum collapses to an **$O(s^2 d^2)$** exact formula:
  $$\beta_{2N-4}(J_G^{d+2}) = D(N; d, d) - \sum_{k=1}^s S_1(N, n_k, d) + \sum_{1 \le j < k \le s} S_2(N, n_j, n_k, d) \quad (d \ge 4),$$
  with an explicit 3-term correction $-\sum_{i<j<k} S_3(n_i, n_j, n_k)$ at $d = 3$ ($t = 5$).

### 3. Exact Closed-Form Threshold Critical Betti Polynomials $\beta_{2N-4}(J_G^{\theta(G)})$
For every boundary regime of Corollary 6.3, the part-sum constraints force exact factored polynomials:
1. **$s = 0$ ($G = K_N$, $\theta = 2$):** $\beta_{2N-4}(J_{K_N}^t) = \frac{1}{N-1}\binom{N+t-3}{t-1}\binom{N+t-4}{t-2}$ for all $t \ge 2$ ($= 1$ at $t = 2$).
2. **$1 \le s \le r - 2$ ($\theta = 4$):** $\beta_{2N-4}(J_G^4) = \frac{(r - s)^2((r - s)^2 - 1)}{12}$ (**completely independent** of all nonsingleton sizes $n_1, \dots, n_s$; equals $1$ whenever $s = r - 2$).
3. **$(r, s) = (3, 2)$ ($G = K_{n_1, n_2, 1}$, $\theta = 6$):** $\beta_{2N-4}(J_G^6) = \binom{n_1+1}{2}\binom{n_2+1}{2}$.
4. **$(r, s) = (6, 6)$ ($\theta = 5$):** $\beta_{2N-4}(J_G^5) = 5 \prod_{k=1}^6 n_k$.
5. **$(r, s) = (4, 4)$ ($\theta = 6$):** $\beta_{2N-4}(J_G^6) = (n_1 n_2 n_3 n_4)^2 + 2\prod_{i=1}^4 \binom{n_i+1}{2} - \sum_{i=1}^4 \binom{n_i+1}{2}\prod_{j \ne i}\binom{n_j}{2}$.
6. **$(r, s) = (3, 3)$ ($\theta = 8$, unique maximum threshold):** With $H_i = \binom{n_i+3}{4}$, $S_i = D(n_i; 3, 1)$, $T_i = D(n_i; 2, 2)$:
   $$\beta_{2N-4}(J_{K_{n_1,n_2,n_3}}^8) = (H_1 + S_1)(H_2 + S_2)(H_3 + S_3) + \sum_{\mathrm{cyc}} T_1 (H_2 H_3 + S_2 S_3) + T_1 T_2 T_3$$
   (e.g. $615$ for $K_{2,2,2}$, $2370$ for $K_{3,2,2}$, $35316$ for $K_{3,3,3}$).
