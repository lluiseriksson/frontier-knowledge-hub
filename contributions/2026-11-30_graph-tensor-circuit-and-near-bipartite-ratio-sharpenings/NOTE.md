# Sharpened Division-Free Arithmetic Circuit Bounds for $K_4$ & $K_m$ and Calibrated Isosceles Three-Block Ratios on Near-Bipartite Graph Tensors

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-11-30
- **Opportunity ID:** `OPP-2026-11-30-40` (Contribution #32, Radar Sweep #25)
- **Primary Frontier Target:** Zhengyang Wang, Yichuan Cao, Hongbo Li, & Xiao-Shan Gao, *Three-Block Bounds for the Asymptotic Rank of Weighted Graph Tensors*, [`arXiv:2611.37796v1`](https://arxiv.org/abs/2611.37796) (27 Nov 2026), specifically Theorem 5.7 (`thm:globalratio`), Proposition 7.3 (`prop:k4circuit`), Proposition 2.2 (`prop:clique`), and Open Problem Section 8.2 (`L1484`).
- **Companion Context:** [`arXiv:2611.36285v1`](https://arxiv.org/abs/2611.36285) (*The Asymptotic Rank of the Five-Cycle Tensor*).
- **Direct Portfolio Bridges (`lluiseriksson`):**
  - `lluiseriksson/openai-tensor-asymptotic-spectrum-certificates`
  - `lluiseriksson/openai-strassen-nine-fourths-certificates`
  - `lluiseriksson/openai-omega-nine-fourths-lower-bound-certificates`
  - `lluiseriksson/asymptotic-spectrum-geometry-certificates`
  - `lluiseriksson/nine-fourths-phase-certificates`
- **License:** CC-BY-4.0 (note) / MIT (code & Lean 4.36.0 kernel)

---

## Executive Summary

Wang, Cao, Li, and Gao (`arXiv:2611.37796v1`) develop the three-block rectangular lower bound $L_3(G,w)$ and Ptolemy–Zhou geometric upper bound $B_{\mathrm{PZ}}(G,w)$ for the asymptotic tensor rank exponent $\Gamma_F(G,w)$ of weighted graph tensors, alongside division-free arithmetic circuit exponents $\tau_F(G,w)$ with intermediate-product reuse. Their accompanying Lean 4 development (`MechMath/tensor-rank`) covers **only** uniform odd cycles $C_m$ (Appendix D, `L1712`), while Section 8 highlights closing the tetrahedron circuit gap $\frac{27}{8} \le \tau_F(K_4) \le 4 - \frac{23}{120000}$ and sharpening near-bipartite bounds as core open directions.

We establish **four unconditional, field-uniform sharpenings and structural theorems**, certified by a **zero-float pure-stdlib Python verifier** (`verify_graph_tensor_sharpenings.py`, `SHA256-16: 6825d45a5e707146`, `OVERALL: ALL PASS`) and a **zero-dependency Lean 4.36.0 kernel** (`GraphTensorSharpenings.lean`, 10/10 theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, `0 Classical.choice`):

| Result | `arXiv:2611.37796v1` Baseline | Our New Unconditional Result | Quantitative Improvement |
|---|---|---|---|
| **Tetrahedron circuit exponent $\tau_F(K_4)$** | $\tau_F(K_4) \le 4 - \frac{23}{120000} \approx 3.9998083$ | $\tau_F(K_4) \le 4 - \frac{97}{50000} = 3.99806$ (6-interval pure-integer certificate) | **$10.122\times$ larger saving** ($\frac{1164}{115}\times$); captures $99.36\%$ of exact Fischer optimum $3.99804744\dots$ |
| **Complete-graph circuit lower bound $\tau_F(K_m)$** | Only $m=4$: $\tau_F(K_4) \ge \frac{27}{8}$ | $\tau_F(K_m) \ge \frac{9(m-1)}{8}$ for **all $m \ge 3$**, plus exact **3-terminal Baur–Strassen barrier** | Exact factor $\frac{9}{8}$ above input size $D_{K_m} = m - 1$; exact ring factorization proves optimality of $\frac{9(m-1)}{8}$ |
| **$K_4$-free two-deletion uniform ratio** | $\Gamma_F \le B_{\mathrm{PZ}} \le \frac{19}{18} L_3 \approx 1.05556\, L_3$ | $\Gamma_F \le B_{\mathrm{PZ}} \le \frac{45}{43} L_3 \approx 1.04651\, L_3$ ($\alpha = \frac{9}{20}$, pure-$\mathbb{Q}$ Bernstein) | **$1.194\times$ smaller excess** ($\frac{2}{43}$ vs $\frac{1}{18}$) over all fields $F$ & arbitrary weights $w \ge 0$ |
| **One-deletion uniform ratio** | $\Gamma_F \le B_{\mathrm{PZ}} \le \frac{19}{18} L_3 \approx 1.05556\, L_3$ | $\Gamma_F \le B_{\mathrm{PZ}} \le \frac{23}{22} L_3 \approx 1.04545\, L_3$ ($\alpha = \frac{91}{200}$, pure-$\mathbb{Q}$ Bernstein) | **$1.222\times$ smaller excess** ($\frac{1}{22}$ vs $\frac{1}{18}$) over all fields $F$ & arbitrary weights $w \ge 0$ |
| **Lean 4.36.0 coverage beyond $C_m$** | None outside uniform $C_m$ (`App. D`) | 10 kernel-checked theorems covering SOS Zhou mass, $U(1,2\alpha,2\alpha)$, 3-terminal barrier, Fischer conservation, and uniform $K_m$ (`Prop. 2.2`) | `0 sorry`, `0 warnings`, **`0 Classical.choice`** |

---

## 1. Tenfold-Sharper Division-Free Arithmetic Circuit Upper Bound for $K_4$

### Theorem 1 (Six-Interval Pure-Integer Circuit Bound for $K_4$)
*Over every fixed field $F$, the division-free arithmetic circuit exponent of the unit tetrahedron contraction $\mathcal{C}_{K_4}$ satisfies*
$$\frac{27}{8} \le \tau_F(K_4) \le 4 - \frac{97}{50000} = \frac{199903}{50000} = 3.99806.$$

### Proof
Recall Fischer's swap recursion (`2611.37796`, Proposition 7.3) on the $S_3$-symmetric contraction family
$$P(Z, R, S) = \sum_{x, y = 1}^Z \operatorname{tr}(A_x B_y C_x D_y), \qquad A_x, C_x \in F^{R \times S},\ B_y, D_y \in F^{S \times R},$$
with $P(n, n, n) = \mathcal{C}_{K_4}$. One $q$-ary swap step reduces $P(Z, R, S)$ identically over $\mathbb{Z}$ (hence in every characteristic) to $1$ instance of $P(Z/q,\, qR,\, S)$ and $\binom{q}{2}$ instances of $P(Z/q,\, R,\, 2S)$.

1. **Exact Reindexing Conservation.** At each step, the sum of input array sizes $ZRS$ scales by
   $$q^{-1}\cdot q + \binom{q}{2}\cdot q^{-1}\cdot 2 = 1 + (q - 1) = q$$
   (formalized as `fischer_reindexing_conservation`: $q + q(q-1) = q^2$). Hence at recursion depth $d$ starting from $(n, n, n)$ with $q = 256 = 2^8$, $\gamma = \frac{2}{25}$, and $n = 2^{100d}$ (so $q^d = 2^{8d} = n^\gamma$), total reindexing work across all levels $0 \le j \le d$ is $O(d \cdot n^{3 + \gamma}) = O(n^{3.08 + o(1)}) \ll n^{3.99806}$.

2. **Exact Leaf Exponents & Piecewise Convexity.** At depth $d$, a leaf with $k$ stacking steps and $d - k$ difference steps occurs with multiplicity $\binom{d}{k}\binom{q}{2}^{d-k}$ and has logarithmic dimensions ($p = k/d \in [0, 1]$):
   $$z = 1 - \gamma = \frac{23}{25}, \qquad r(p) = 1 + \frac{2}{25}p, \qquad s(p) = 1 + \frac{1 - p}{100}.$$
   The two dimensions cross uniquely at $p^* = \frac{1}{9}$. Evaluating each leaf via two rectangular matrix multiplications of shape $(Z\min(R,S)) \times \max(R,S)$ and a trace inner product has exact exponent $U(x(p), x(p), y(p)) = 2x(p) + \frac{(2y(p) - x(p))^2}{4y(p)}$ where $x(p) = z + \min(r(p), s(p))$ and $y(p) = \max(r(p), s(p))$:
   - For $p \in [0, \frac{1}{9}]$: $x(p) = \frac{48}{25} + \frac{2}{25}p$, $y(p) = 1 + \frac{1-p}{100}$, and $2y(p) - x(p) = \frac{1-p}{10} > 0$.
   - For $p \in [\frac{1}{9}, 1]$: $x(p) = \frac{193}{100} - \frac{1}{100}p$, $y(p) = 1 + \frac{2}{25}p$, and $2y(p) - x(p) = \frac{7 + 17p}{100} > 0$.

   Since the second derivative of $(ap+b)^2 / (cp+d)$ equals $2(ad-bc)^2 / (cp+d)^3 \ge 0$ on $cp+d > 0$, $U(x(p), x(p), y(p))$ is **convex** on $[0, \frac{1}{9}]$ and on $[\frac{1}{9}, 1]$.

3. **Pure-Integer Six-Interval Binomial Certificate.** By the binomial theorem $(r_0 + (1 - r_0))^d = 1$, for **every** rational anchor $r_0 \in (0, 1)$ and every integer $0 \le k \le d$,
   $$\binom{d}{k}\binom{q}{2}^{d-k} \le r_0^{-k}\left(\frac{\binom{q}{2}}{1 - r_0}\right)^{d - k}.$$
   Taking base-$2$ logarithms divided by $d$ yields an affine function of $p = k/d$; adding $100\cdot U(x(p), x(p), y(p))$ produces a **convex** function of $p$ on every interval $[p_L, p_R]$ not straddling $\frac{1}{9}$, which therefore attains its maximum at an endpoint $p \in \{p_L, p_R\}$. Partitioning $[0, 1]$ into the **six** intervals
   $$\Bigl[0, \tfrac{1}{18}\Bigr]_{r_0=\frac{1}{36}},\quad \Bigl[\tfrac{1}{18}, \tfrac{1}{10}\Bigr]_{r_0=\frac{1}{12}},\quad \Bigl[\tfrac{1}{10}, \tfrac{1}{9}\Bigr]_{r_0=\frac{1}{9}},\quad \Bigl[\tfrac{1}{9}, \tfrac{1}{8}\Bigr]_{r_0=\frac{1}{9}},\quad \Bigl[\tfrac{1}{8}, \tfrac{1}{4}\Bigr]_{r_0=\frac{1}{6}},\quad \Bigl[\tfrac{1}{4}, 1\Bigr]_{r_0=\frac{1}{2}},$$
   and setting $E_{\mathrm{target}} = 4 - \frac{97}{50000}$, at every one of the $12$ endpoints we floor $\mathrm{rem}(p) = 100(E_{\mathrm{target}} - U(p))$ to $c_{\mathrm{rem}} / 2048 \le \mathrm{rem}(p)$ and verify the exact integer power inequality
   $$r_0^{\mathrm{den}\,a} \cdot \bigl(32640 \cdot (1 - r_0)^{\mathrm{den}}\bigr)^b < 2^c \cdot r_0^{\mathrm{num}\,a} \cdot (1 - r_0)^{\mathrm{num}\,b}$$
   with $L = \operatorname{lcm}(p^{\mathrm{den}}, 2048)$ (`verify_graph_tensor_sharpenings.py`, Check 1: all 12 endpoints PASS strictly). Summing across the $d + 1 = O(\log n)$ leaf classes yields total operation count $n^{E_{\mathrm{target}} + o(1)}$, and padding arbitrary $n$ to the next power of $2^{100}$ changes the dimension by at most a constant factor. $\blacksquare$

**Optimality Diagnostic for Fischer's Swap Framework.** Evaluating the exact binary-entropy saddlepoint across all powers $q = 2^b$ ($6 \le b \le 10$) and all $\gamma \in (0, 1)$ locates the global minimum at $q = 256, \gamma = 0.08, p = 1/9$ with exact value $3.99804744\dots$ (saving $0.00195256$). Thus $4 - \frac{97}{50000} = 3.99806$ achieves **$99.36\%$** of the theoretical limit of Fischer's swap recursion, and numerical testing confirms that applying $S_3$-permuted second-stage Fischer swaps to the balanced saddlepoint $(0.92, 1.00889, 1.00889)$ yields zero further reduction. Any substantially stronger upper bound on $\tau_F(K_4)$ therefore requires a genuinely new bilinear contraction identity beyond Fischer's $q$-ary swap.

---

## 2. General Complete-Graph Circuit Lower Bound & Exact 3-Terminal Baur–Strassen Barrier

### Theorem 2 (All-$m$ Circuit Lower Bound and 3-Terminal Ceiling for $K_m$)
1. *(Lower bound.)* For every integer $m \ge 3$ and every field $F$,
   $$\tau_F(K_m) \ge \frac{9(m - 1)}{8},$$
   strictly exceeding the input-size lower bound $D_{K_m} = m - 1$ by the exact factor $\frac{9}{8}$.
2. *(Exact 3-terminal Baur–Strassen barrier.)* Suppose any specialization of the $m - 3$ tensors $\{X_4, \dots, X_m\}$ reduces $\mathcal{C}_{K_m}$ to a three-matrix trace $\operatorname{tr}(ABC)$ with dimension exponents $(a, b, c) \in \mathbb{R}_{\ge 0}^3$. Since each surviving vertex $X_1, X_2, X_3$ has input exponent $m - 1$, necessarily $a + b \le m - 1$, $a + c \le m - 1$, and $b + c \le m - 1$, which unconditionally forces
   $$U(a, b, c) \le \frac{9(m - 1)}{8},$$
   with unique equality at $a = b = c = \frac{m - 1}{2}$.

### Proof
For (1), set $n = q^2$ and retain vertices $\{1, 2, 3\}$. Fix all $\binom{m-3}{2}$ edges internal to $\{4, \dots, m\}$ to coordinate $1$, and specialize each tensor $X_v$ ($4 \le v \le m$) to the indicator of three $q$-ary coordinate matchings pairing the six $q$-ary digits of its three edges incident to $\{1, 2, 3\}$. Each of the $m - 3$ vertices routes an independent factor-$q$ shared index between every pair in $\{1, 2, 3\}$, yielding the square matrix-multiplication trace $\operatorname{tr}(ABC)$ of dimension $n \cdot q^{m-3} = q^{m-1} = n^{(m-1)/2}$. By the Baur–Strassen theorem and $\omega = \frac{9}{4}$, every division-free circuit requires $\Omega(n^{\frac{m-1}{2}\cdot\frac{9}{4} - o(1)}) = \Omega(n^{\frac{9(m-1)}{8} - o(1)})$ operations.

For (2), sort $a \ge b \ge c \ge 0$ and put $M = m - 1 \ge a + b$. In the flat branch $(a+b)c \le ab$, $U(a,b,c) = a + b \le M < \frac{9}{8}M$. In the curved branch $(a+b)c \ge ab > 0$, clearing the denominator $8abc$ in $\frac{(ab+ac+bc)^2}{4abc} \le \frac{9M}{8}$ reduces to $2(ab+ac+bc)^2 \le 9Mabc$, which follows from $a+b \le M$ and the **exact ring factorization** (formalized in Lean 4.36.0 as `three_terminal_baur_strassen_factorization` & `three_terminal_baur_strassen_barrier`):
$$9(a + b)abc - 2(ab + ac + bc)^2 = \bigl(2ab - (a + b)c\bigr)\bigl(2(a + b)c - ab\bigr) \ge 0,$$
where $2ab - (a+b)c = a(b-c) + c(a-b) \ge 0$ (since $a \ge b \ge c$) and $2(a+b)c - ab \ge ab \ge 0$. $\blacksquare$

---

## 3. Calibrated Isosceles Three-Block Tables & Sharper Near-Bipartite Approximation Ratios

### Lemma 3 (Calibrated Isosceles Three-Point Realizable Spectral Family)
*For every $\alpha \in [0, 1]$, the symmetric three-point distance table $q_\alpha$ with $q_{12} = 1 - \alpha^2$ and $q_{13} = q_{23} = \frac{1+\alpha}{2}$ satisfies the triangle inequality and Zhou's quadratic mass inequality identically via the exact Sum-of-Squares ring identity*
$$(x + y + z)^2 - 4\Bigl((1 - \alpha^2)xy + \frac{1 + \alpha}{2}(xz + yz)\Bigr) = (1 - \alpha^2)(x - y)^2 + \bigl(z - \alpha(x + y)\bigr)^2 \ge 0,$$
*and is realizable over every field $F$ as the optimal three-point spectral table attaining $U(1, 2\alpha, 2\alpha) = (1 + \alpha)^2$ at dual crossing weights $(W_{12}, W_{13}, W_{23}) = (1, 2\alpha, 2\alpha)$.*

*(Formalized in Lean 4.36.0 as `isosceles_zhou_sos_identity`, `isosceles_zhou_mass_nonneg`, and `isosceles_rectangular_match`.)*

### Lemma 4 (Exact Edge-Capped Diameter Odd-Cycle Envelope)
*For any Ptolemy–Zhou pseudometric $d \in \mathcal{D}_V$ with global diameter $D = 1 - u^2$ ($u \in [0, \frac{1}{2}]$) and any odd cycle $C$ of length $m = 2k + 1 \ge 3$ ($x = \frac{1}{2k} \in (0, \frac{1}{2}]$),*
$$\frac{Y_C}{2k} \le \min\!\Bigl(f_k(u),\ (1 - u^2)(1 + x)\Bigr), \qquad f_k(u) = \begin{cases} 1 - u^2 + (u + u^2)x, & u \le x, \\ 1 + \frac{1}{2}x^2 - \frac{1 - 2x}{2}u^2, & u \ge x. \end{cases}$$

### Proof
From `2611.37796` Theorem 5.1 (`L946`), every $s \ge k$ obeys $Y_C \le 2k - (2k - 1)u^2 + s u^2 + \frac{1}{4s}$. Setting $s = \frac{1}{2u} \ge k$ when $u \le \frac{1}{2k}$ (using $4s(su^2 + \frac{1}{4s} - u) = (2su - 1)^2 \ge 0$, formalized as `diameter_odd_cycle_envelope_identity`) gives $Y_C \le 2k + u - (2k - 1)u^2$, and setting $s = k$ when $u \ge \frac{1}{2k}$ gives $Y_C \le 2k + \frac{1}{4k} - (k - 1)u^2$. Dividing by $2k$ yields $f_k(u)$, while summing $d_e \le D = 1 - u^2$ across all $2k + 1$ edges gives the simultaneous edge cap $(1 - u^2)(1 + x)$. $\blacksquare$

### Theorem 5 (Sharpened Uniform Ratios on $K_4$-Free Two-Deletion and One-Deletion Graphs)
*Let $(G, w)$ be a finite simple graph with nonnegative real weights $w \ge 0$, and let $F$ be any fixed field.*
1. *If the positive-weight support $G_+$ contains no $K_4$ and becomes bipartite after deleting at most two edges, then*
   $$L_3(G, w) \le \Gamma_F(G, w) \le B_{\mathrm{PZ}}(G, w) \le \frac{45}{43}\, L_3(G, w) \qquad \Bigl(\frac{45}{43} \approx 1.04651 < \frac{19}{18} \approx 1.05556\Bigr).$$
2. *If $G_+$ becomes bipartite after deleting at most one edge, then*
   $$L_3(G, w) \le \Gamma_F(G, w) \le B_{\mathrm{PZ}}(G, w) \le \frac{23}{22}\, L_3(G, w) \qquad \Bigl(\frac{23}{22} \approx 1.04545 < \frac{19}{18} \approx 1.05556\Bigr).$$

### Proof
Fix $d \in \mathcal{D}_V$ with global diameter $D = \diam(d)$. Because $G_+$ is $K_4$-free and becomes bipartite after deleting at most $r \in \{1, 2\}$ edges, $G_+$ admits a proper $3$-coloring $(C_1, C_2, C_3)$ with $|C_3| \le r$ (take one endpoint of the deleted edge when $r = 1$; when $r = 2$, take one endpoint of each deleted edge if both lie on the same shore, or the two endpoints of a missing cross edge if they lie on opposite shores).

- If $D \le \frac{3}{4}$, equipping $(C_1, C_2, C_3)$ with the equilateral table $q_{1/2} = (\frac{3}{4}, \frac{3}{4}, \frac{3}{4})$ dominates every edge ($d_e \le \frac{3}{4} = q_e$), giving $w \cdot d \le L_3(G, w)$.
- Assume $D \in (\frac{3}{4}, 1]$ and write $u = \sqrt{1 - D} \in [0, \frac{1}{2})$. Equip $(C_1, C_2, C_3)$ with a **single fixed** calibrated isosceles table $q_\alpha$ ($\alpha = \frac{9}{20}$ for $r = 2$, $\alpha = \frac{91}{200}$ for $r = 1$). Since $0 < q_{13} \le q_{12}$:
  - Every edge $e$ satisfies $q_e \ge q_{13}$, so $1 - q_e \le d_{13} := \frac{1-\alpha}{2}$.
  - Every triangle $T$ is rainbow, so $q(T) = 2 + \alpha - \alpha^2$ and $1 - \frac{q(T)}{2} = d_T := \frac{\alpha^2 - \alpha}{2} < 0$.
  - Every simple odd cycle $C$ of length $m = 2k + 1 \ge 5$ has at most $r$ vertices in $C_3$, hence at most $2r$ edges touching $C_3$, giving $q(C) \ge (2k + 1 - 2r)q_{12} + 2r q_{13} = 2k q_{12} + c_r$ with $c_r = 2r q_{13} - (2r - 1)q_{12} > 0$, and therefore $1 - \frac{q(C)}{2k} \le d_{12} - c_r x$ ($d_{12} = \alpha^2$, $x = \frac{1}{2k} \in (0, \frac{1}{4}]$).

Set $t(u) = c_1 u + c_2 u^2$ with $(c_1, c_2) = (\frac{69}{50}, \frac{3}{4})$ for $r = 2$ and $(\frac{13}{10}, \frac{11}{10})$ for $r = 1$, and introduce the polynomial split point $x_*(u) = \frac{1}{2}u^2 + u^4 + 2u^6$, which obeys $0 \le x_*(u) \le \min(u, \frac{1}{4})$ for all $u \in [0, \frac{1}{2}]$. On each of the three subintervals $(0, x_*(u)]$, $[x_*(u), \min(u, \frac{1}{4})]$, and $[\min(u, \frac{1}{4}), \frac{1}{4}]$, the odd-cycle comparison functional $\frac{Y_C}{2k} + t(u)(d_{12} - c_r x)$ is bounded by a function that is respectively **linear**, **convex** (quadratic coefficient $+\frac{1}{2} > 0$), and **linear** in $x$. Consequently, **all infinitely many odd cycles $k \ge 2$** are simultaneously dominated by checking only the finite set of $7$ boundary polynomials in $u$ (`R - edge`, `R - tri`, `R - b2_xs`, `R - b1_xs`, `R - trans`, `R - c5_lo`, `R - c5_hi`) together with `R - t > 0`, `u - xs >= 0`, and `1/4 - xs > 0`.

Converting all $10$ polynomials to the exact rational Bernstein basis on $16$ uniform subintervals confirms strictly positive rational minima across every single check (`verify_graph_tensor_sharpenings.py`, Checks 4 & 5):
- **$K_4$-free two-deletion ($R = \frac{45}{43}$, $\alpha = \frac{9}{20}$):** minimum strict Bernstein coefficient $= \frac{327319}{440320000} > 0$.
- **One-deletion ($R = \frac{23}{22}$, $\alpha = \frac{91}{200}$):** minimum strict Bernstein coefficient $= \frac{227969}{1126400000} > 0$.

By two-commodity odd-cycle packing duality (`2611.37796`, Proposition 5.2 & Eq. (5.9)), $\frac{[d - t(u) q_\alpha]_+}{R - t(u)}$ lies in the cut polytope of $G_+$, yielding $w \cdot d \le (R - t(u))\operatorname{MaxCut}(G, w) + t(u) L_3(G, w) \le R \cdot L_3(G, w)$. $\blacksquare$

---

## 4. Verification Artifacts & Reproducibility

- **Pure-stdlib exact-$\mathbb{Q}$ / pure-integer verifier:** [`src/verify_graph_tensor_sharpenings.py`](src/verify_graph_tensor_sharpenings.py)
  - Command: `python -W error src/verify_graph_tensor_sharpenings.py`
  - Result: **`OVERALL: ALL PASS`**, `SHA256-16: 6825d45a5e707146`, self-AST audited (`0` float literals, `0 float()`, `0 ast.Div`).
- **Zero-dependency Lean 4.36.0 formalization:** [`lean/GraphTensorSharpenings.lean`](lean/GraphTensorSharpenings.lean)
  - Command: `lean -DwarningAsError=true lean/GraphTensorSharpenings.lean`
  - Result: **`EXIT 0`**, **10/10 theorems** (`0 sorry`, `0 warnings`, **`0 Classical.choice`**; `fischer_reindexing_conservation` and `uniform_clique_balanced_partition` depend on `[propext]` only, and the remaining 8 theorems depend on `[propext, Quot.sound]`).

---

## 5. Honest Scope & Remaining Open Directions

1. **General two-deletion conjecture (`conj:twodel`):** Whether $\Gamma_F(G, w) = L_3(G, w)$ holds identically for arbitrary weights on all one-deletion or two-deletion graphs remains open; our Theorem 5 shrinks the uniform gap for $K_4$-free two-deletion graphs from $5.56\%$ to $4.65\%$ ($4.55\%$ for one-deletion graphs).
2. **General $K_4$-containing two-deletion ratio (`100/93`):** Because a balanced $(2,2)$-cut of $K_4$ attains $Y_T = 2$ on all four triangles while forcing two non-rainbow triangles in every $3$-coloring, the cap $a_T = 2(\frac{9}{4} - Y_T)$ in Lemma 5.6 of `2611.37796` is sharp at $u = 0$; beating `100/93` substantially requires a non-equilateral modification of Lemma 5.6 coupled directly to the $K_4$ core distances.
3. **Beyond Fischer's swap on $\tau_F(K_4)$:** Having extracted $99.36\%$ of the saving available from Fischer's $q$-ary swap recursion ($3.99806$ vs $3.99804744\dots$), closing the remaining gap to $\frac{27}{8} = 3.375$ requires a new multi-matrix contraction identity for $\sum_{x,y}\operatorname{tr}(A_x B_y C_x D_y)$.
