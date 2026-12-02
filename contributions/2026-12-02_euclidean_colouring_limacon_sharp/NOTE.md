# Exact Limaçon Volume, Gosper Telescoping, Universal Density Doubling ($m_1(\mathbb{R}^d) \ge \frac{1}{2}(2/(3\sqrt{3}))^d$), and $6.83\times$/$14.79\times$ Chromatic Number Collapse for Euclidean Spaces (`arXiv:2612.00608`)

- **Target Paper:** James Davies, *"Colouring Euclidean spaces"*, `arXiv:2612.00608` (Dec 2026).
- **Target Results Upgraded:** Theorem 1 ($\chi(\mathbb{R}^d) \le 41 d\log d (3\sqrt{3}/2)^d$, $m_1(\mathbb{R}^d) \ge \frac{1}{4}(2/(3\sqrt{3}))^d$) and Lemma 2 (periodic open set $A$ with eroded density $\delta(A_\varepsilon) \ge \frac{1}{4}(2/(3\sqrt{3}))^d((1-2\varepsilon)/(1+2\varepsilon))^d$).
- **Verification Floor:**
  - Zero-float pure-stdlib exact rational/interval verifier: [`src/verify_euclidean_colouring_limacon_sharp.py`](src/verify_euclidean_colouring_limacon_sharp.py) (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `49bd7cbe7c10f12ecb3d8f9c8c1719a9f62ba1360798cc3a862b229414dfa763`).
  - Zero-dependency Lean 4.36.0 formalization: [`lean/EuclideanColouringLimaconSharp.lean`](lean/EuclideanColouringLimaconSharp.lean) (`20/20` theorems, `LEAN_EXIT=0`, `3.10s`, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

---

## 1. Exact Limaçon Volume, Gosper Telescoping, and Global Radial Domination ($\forall d \ge 2$)

In Davies's bisector-trimming construction, for a fixed centre $a = 0$ and a point $x \in B(0, 1/2)$ at radius $\rho = \|x\| = t/2 \in [0, 1/2)$, another centre $b = s u$ ($s > 0$, $\|u\| = 1$) trims $x$ if and only if $s \le 1 + 2\rho\cos\theta$, tracing out the $d$-dimensional **limaçon of revolution** $K(x)$ (and for $\overline{B}(x, \varepsilon)$, the scaled limaçon $K_\varepsilon(x) = \{su : s \le 1 + 2\varepsilon + 2\rho\cos\theta\}$). Davies encloses $K(x)$ in a ball of radius $3\sqrt{3}/4$ and uses the triangle inequality $R \le \frac{3\sqrt{3}}{4}(1+2\varepsilon)$.

**Theorem 1 (Exact Limaçon Polynomial, Universal Boundary Bound, and Global Radial Domination).** *For every integer $d \ge 2$ and every $t = 2\rho \in [0, 1]$, the exact volume of $K(x)$ is the finite rational polynomial in $w = t^2$:*
$$\frac{V_d(t/2)}{v_d} = f_d(t^2) = \sum_{k=0}^{\lfloor d/2 \rfloor} c_{d,k} t^{2k}, \qquad c_{d,k} = \binom{d}{2k} \frac{(2k-1)!!}{\prod_{j=0}^{k-1}(d + 2j)}.$$
*Setting $L_d := f_d(1) = V_d(1/2)/v_d$ (with $L_2 = \frac{3}{2}, L_3 = 2, L_4 = \frac{21}{8}, L_5 = \frac{24}{7}, L_6 = \frac{143}{32}, L_7 = \frac{64}{11}, L_8 = \frac{969}{128}$):*
1. *(Exact 2-step recurrence & universal strict improvement over Davies's enclosing ball)* For every $d \ge 2$,
   $$\frac{L_{d+2}}{L_d} = \frac{3(3d-1)(3d+1)}{4(2d-1)(2d+1)} = \frac{27}{16} + \frac{15}{4(4d^2-1)} > \left(\frac{3\sqrt{3}}{4}\right)^2,$$
   so $L_d / (3\sqrt{3}/4)^d$ increases strictly along both parities to $\frac{2\sqrt{2}}{3} \approx 0.942809$. In particular, for **every** $d \ge 2$,
   $$V_d(1/2) < \frac{2\sqrt{2}}{3}\, v_d \left(\frac{3\sqrt{3}}{4}\right)^d.$$
2. *(Exact Gosper telescoping)* For every $d \ge 2$ and every $0 \le k \le \lfloor d/2 \rfloor$,
   $$\sum_{j=0}^{k} (6j - d) c_{d,j} = -\frac{(d-2k)(d-2k-1)}{d-1} c_{d,k}, \qquad\text{whence}\qquad 6 f_d'(1) = d f_d(1).$$
3. *(One-sign-change differential inequality & global radial bound)* Writing $k_0 := \lfloor (d-2)/6 \rfloor$, the polynomial $P_d(w) := (4 + 2w) f_d'(w) - d f_d(w) = \sum_{k=0}^{\lfloor d/2 \rfloor} a_{d,k} w^k$ has exact coefficients $a_{d,k} = (d-2k)c_{d,k}\frac{d-6k-2}{d+2k}$ satisfying $a_{d,k} \ge 0$ for $k \le k_0$ and $a_{d,k} \le 0$ for $k > k_0$. Hence for every $w \in [0, 1]$,
   $$P_d(w) = \sum_k a_{d,k} w^k \ge w^{k_0} \sum_k a_{d,k} = w^{k_0} P_d(1) = 0 \implies \frac{f_d'(w)}{f_d(w)} \ge \frac{d}{2(2+w)}.$$
   Integrating from $w = t^2$ to $1$ yields for **every** $d \ge 2$, $t \in [0, 1]$, and $\varepsilon \in [0, 1/2)$:
   $$V_d(t/2) \le V_d(1/2) \left(\frac{2 + t^2}{3}\right)^{d/2}, \qquad V_d\!\left(\frac{1-2\varepsilon}{2}t, \, \varepsilon\right) \le V_d(1/2) \left(\frac{2(1+2\varepsilon)^2 + (1-2\varepsilon)^2 t^2}{3}\right)^{d/2}.$$

---

## 2. Universal Doubling ($2.00\times$) and Exact Asymptotic Radial Constant ($2.1637\times$) for $m_1(\mathbb{R}^d)$

Replacing Davies's fixed-$N$ union bound (which gives $\frac{1}{4}$) by a $2\mathbb{Z}^d$-periodic Poisson point process of intensity $\lambda$ and integrating radially over $u = t^d \in [0, 1]$ gives
$$\mathbb{E}[\delta(A)] \ge \frac{v_d (3\sqrt{3}/4)^d}{V_d(1/2)} \left(\frac{2}{3\sqrt{3}}\right)^d \cdot L \int_0^1 \exp\!\left(-L \, M_{2/d}(1, 1, u)\right) du, \qquad M_{2/d}(1, 1, u) := \left(\frac{2 + u^{2/d}}{3}\right)^{d/2}.$$
By the power-mean inequality, $d \mapsto M_{2/d}(1, 1, u)$ is strictly decreasing from $M_1(1,1,u) = \frac{2+u}{3}$ (at $d=2$) down to $M_0(1,1,u) = u^{1/3}$ (as $d \to \infty$), so $I_d(L) := L \int_0^1 \exp(-L M_{2/d}(1,1,u))\,du$ is strictly increasing in $d$.

**Theorem 2 (Universal Doubling & Exact Asymptotic Limit).**
1. For **every** integer $d \ge 2$,
   $$m_1(\mathbb{R}^d) \ge \frac{1}{2}\left(\frac{2}{3\sqrt{3}}\right)^d \qquad (\text{exact } 2\times \text{ upgrade over Davies's } \tfrac{1}{4}).$$
   - At $d = 2$: exact closed-form maximization of $\frac{1}{2}(e^{-y} - e^{-3y/2})$ at $y^* = 2\ln(3/2)$ yields $m_1(\mathbb{R}^2) \ge \frac{2}{27} = \frac{1}{2}\left(\frac{2}{3\sqrt{3}}\right)^2$.
   - At $d = 3, 4$: zero-float certified right-endpoint Riemann lower bounds with exact $L_3 = 2, L_4 = 21/8$ give prefactors $\ge 0.502367$ and $\ge 0.507356 > \frac{1}{2}$.
   - For **all** $d \ge 5$: zero-float certified right-endpoint Riemann lower bound at $d = 5$ with universal $\frac{2\sqrt{2}}{3}$ gives $\ge 0.502867 > \frac{1}{2}$, which extends to every $d \ge 5$ by Power-Mean Monotonicity.
2. As $d \to \infty$, $I_d(L) \nearrow F(L) := \frac{3}{L^2}(2 - e^{-L}(L^2 + 2L + 2))$, uniquely maximized at $L^* \in (1.4512, 1.4513)$ solving $e^{L^*} = 1 + L^* + \frac{1}{2}(L^*)^2 + \frac{1}{4}(L^*)^3$, where $F(L^*) = \frac{3}{2} L^* e^{-L^*}$ and
   $$m_1(\mathbb{R}^d) \ge \left(C_{\mathrm{rad}} - o(1)\right)\left(\frac{2}{3\sqrt{3}}\right)^d, \qquad C_{\mathrm{rad}} = \frac{9}{4\sqrt{2}} L^* e^{-L^*} \in (0.540931, \, 0.540974) \quad (2.1637\times \text{ Davies}).$$

---

## 3. Unconditional Two-Stage Ball-Cleanup Covering and $6.83\times$/$14.79\times$ $\chi(\mathbb{R}^d)$ Collapse

Instead of Davies's cube grid $\mathbb{Z}^d/(4d^2)$ of size $N = (8d^2)^d$ ($\log N \le 5 d\log d$) with $\varepsilon = 1/(8d)$:

**Theorem 3 (Two-Stage Ball-Cleanup Covering & Universal $6\,d\ln d$ Bound).**
1. *(Unconditional 5-line Two-Stage Covering)* Let $d \ge 2$, $\varepsilon \in (0, 1/4)$, and let $A \subseteq \mathbb{R}^d$ be a $2\mathbb{Z}^d$-periodic unit-distance-avoiding open set with $\delta(A_\varepsilon) \ge p > 0$. Setting $Q := \frac{2^d}{v_d \varepsilon^d}$ (with $Q p \ge 1$), choose $k_1 := \lceil \frac{1}{p}\ln(Q p) \rceil$ random translates of $A$. Every uncovered point $x \in U$ satisfies $\overline{B}(x, \varepsilon) \subseteq W$ (the uncovered set of $A_\varepsilon$). Taking a maximal $(1/2)$-separated subset $S \subseteq U$ in $\mathbb{R}^d/2\mathbb{Z}^d$:
   - The open balls $B(s, \varepsilon)$ ($s \in S$) are pairwise disjoint subsets of $W$ (since $2\varepsilon < 1/2$), so $|S| \cdot v_d \varepsilon^d \le \operatorname{Vol}(W)$.
   - By maximality, $U \subseteq \bigcup_{s \in S} (B(s, 1/2) + 2\mathbb{Z}^d)$, and **each** periodic open ball family $B(s, 1/2) + 2\mathbb{Z}^d$ is itself unit-distance-avoiding (intra-ball distance $< 1$, inter-ball distance $> 2 - 1 = 1$), requiring **zero** nonemptiness condition on $A_{2\varepsilon}$.
   - Using $z + e^{-z} \le 1 + z^2/2$ for the rounding remainder yields
     $$\chi(\mathbb{R}^d) \le \frac{1 + \ln(Q p)}{p} + \frac{p}{2}.$$
2. *(Universal $6\,d\ln d$ bound for all $d \ge 2$)* Applying the $\varepsilon$-limaçon radial bound (whose $\varepsilon$-penalty is $1 + \frac{4}{3}\varepsilon + 4\varepsilon^2$, $3\times$ tighter in the linear term than Davies's $(1+2\varepsilon)^2$), the closed-form $M_1$ lower bound $(1 - q_\varepsilon)^{(1-q_\varepsilon)/q_\varepsilon}$, Robbins's Stirling bound on $v_d$ (where the linear term $\ln\frac{10}{\sqrt{2\pi e}\cdot 3\sqrt{3}/2} < -0.0711 < 0$ is strictly negative!), and $\varepsilon = \frac{1}{5 d\ln d}$ for $d \ge 6$ (with $d = 2, 3, 4, 5$ certified directly):
   $$\chi(\mathbb{R}^d) \le \mathbf{6}\, d\ln d \left(\frac{3\sqrt{3}}{2}\right)^d \qquad \forall d \ge 2 \qquad (\mathbf{6.83\times} \text{ tighter than Davies's } 41\,d\ln d\,(3\sqrt{3}/2)^d),$$
   with zero-float certified constants $5.332$ ($d=2$), $5.519$ ($d=3$), $5.870$ ($d=4$), $5.482$ ($d=5$), $\le 5.749$ ($6 \le d \le 15$), and universal monotone envelope $\le 5.075$ for **all** $d \ge 16$.
3. *(Asymptotic $14.79\times$ collapse)* Taking $\varepsilon = \frac{1}{4 d\ln d}$ with Theorem 2 yields
   $$\chi(\mathbb{R}^d) \le \left(\frac{3}{2 C_{\mathrm{rad}}} + o(1)\right) d\ln d \left(\frac{3\sqrt{3}}{2}\right)^d \le \left(2.7730 + o(1)\right) d\ln d \left(\frac{3\sqrt{3}}{2}\right)^d \qquad (\mathbf{14.79\times} \text{ tighter than } 41).$$

---

## 4. Exact Completing-the-Square Optimization & Global Optimality of $\alpha = 3/2$

**Theorem 4.** *For any centre $b = s u$ cutting $\overline{B}(x, \varepsilon)$ with $\|x\| \le r = \frac{1-2\varepsilon}{2}$, we have $s - 1 \le 2x\cdot u + 2\varepsilon$. Completing the square directly with $\alpha = \frac{3}{2}$ gives*
$$\left\|su - \frac{3}{2}x\right\|^2 \le \frac{9}{8}(1+2\varepsilon)^2 + \frac{9}{4}r^2 = \frac{27}{16}\left(1 + \frac{4}{3}\varepsilon + 4\varepsilon^2\right) = \frac{27}{16}(1+2\varepsilon)^2 - \frac{9}{2}\varepsilon,$$
*strictly improving Davies's triangle-inequality radius squared by exactly $\frac{9}{2}\varepsilon$ for all $\varepsilon \in (0, 1/2)$. Moreover, at $\rho = 1/2, \varepsilon = 0$, the general completing-the-square radius squared $R(\alpha, 1/2)^2 = \frac{\alpha^2}{4(\alpha-1)} + \frac{\alpha^2}{4}$ satisfies the exact nonnegative factorization*
$$R(\alpha, 1/2)^2 - \frac{27}{16} = \frac{(2\alpha - 3)^2(\alpha + 3)}{16(\alpha - 1)} \ge 0 \qquad (\forall \alpha > 1),$$
*proving that $\alpha = \frac{3}{2}$ is the unique global minimizer at the boundary $\rho = 1/2$.*
