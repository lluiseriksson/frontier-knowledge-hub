# Fourth-Order Sharp Spherical Rellich & Helmholtz–Rellich Inequalities on the Unit Ball

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Date:** 2026-11-29  
**Target Paper:** Ali Barki, Shubham Gupta, Yaozhong Qiu, *A Rellich-type inequality for the sphere*, [`arXiv:2611.34822v1`](https://arxiv.org/abs/2611.34822v1) (25 Nov 2026)  
**Target Repositories:** [`lluiseriksson/harmonic-uncertainty-frame-geometry`](https://github.com/lluiseriksson/harmonic-uncertainty-frame-geometry), [`lluiseriksson/pde-spectral-energy-cfl-geometry`](https://github.com/lluiseriksson/pde-spectral-energy-cfl-geometry)  
**Verification:** Zero-dependency Lean 4.36.0 (`-DwarningAsError=true`, `0 sorry`, `0 Classical.choice`) + pure-stdlib exact-$\mathbb{Q}$ SHA-256 certificate suite (`OVERALL: ALL PASS`)  
**Licenses:** Text `CC-BY-4.0`, Code/Lean `MIT` (developed with transparent Google Antigravity AI assistance).

---

## 1. Summary of Improvements over Barki–Gupta–Qiu (`arXiv:2611.34822v1`)

Barki, Gupta, and Qiu (Nov 2026) proved that for all $u \in C_c^\infty(B^d)$ on the unit ball $B^d = \{x \in \mathbb{R}^d : |x| < 1\}$,
$$\int_{B^d} |(\Delta + 1) u|^2 \, dx \;\ge\; C_d^{\mathrm{BGQ}} \int_{B^d} \frac{|u|^2}{(1 - |x|^2)^2} \, dx, \qquad C_1^{\mathrm{BGQ}} = 3, \quad C_d^{\mathrm{BGQ}} = 8d^2 + 16d - 32 \;\; (d \ge 2),$$
establishing three-order asymptotic sharpness $C_d^{\mathrm{opt}} = 8d^2 + 16d - 32 + O(d^{-1})$ as $d \to \infty$, and posed as an open question the systematic extension to general operators beyond $\Delta + 1$.

By retaining a **second Hardy square** with exponent $n = 2$ and parameter $C = 4$ alongside Barki–Gupta–Qiu's $n = 1, C = 4$ square—rather than forcing the $(1-r^2)^{-2}|\nabla u|^2$ coefficient to vanish—we uncover an **exact $\lambda$-independent four-square divergence identity** that simultaneously yields four sharp theorems:

1. **Universal Closed-Form Helmholtz–Rellich Inequality (Theorem 1):** For **every** $d \ge 1$, **every** real Helmholtz parameter $\lambda \in \mathbb{R}$, and **every** $u \in C_c^\infty(B^d)$,
   $$\int_{B^d} |(\Delta + \lambda) u|^2 \, dx \;\ge\; \frac{8d(d^2 + 8d + 12 - 4\lambda)}{d + 6} \int_{B^d} \frac{|u|^2}{(1 - |x|^2)^2} \, dx.$$
2. **All-Dimension Strict Sharpening & Fourth-Order Asymptotic Sharpness (Corollary 1.1):** At $\lambda = 1$, this unifies $d = 1$ and $d \ge 2$ into a single formula
   $$C_d^{\mathrm{new}} = \frac{8d(d^2 + 8d + 8)}{d + 6} = 8d^2 + 16d - 32 + \frac{192}{d + 6},$$
   strictly improving Barki–Gupta–Qiu in **every dimension $d \ge 1$** ($6.48\times$ at $d = 1$: $\frac{136}{7}$ vs $3$; $+24$ at $d=2$: $56$ vs $32$; $+\frac{64}{3}$ at $d=3$: $\frac{328}{3}$ vs $88$; $+\frac{96}{5}$ at $d=4$: $\frac{896}{5}$ vs $160$; $+\frac{192}{d+6}$ for all $d \ge 2$) and upgrading asymptotic sharpness from three orders ($O(d^{-1})$) to **four orders ($O(d^{-2})$)** with exact uniform gap:
   $$C_d^{\mathrm{new}}(\lambda) \;\le\; C_d^{\mathrm{opt}}(\lambda) \;\le\; C_d^{\mathrm{new}}(\lambda) + \frac{48\lambda^2}{(d+6)(d+8)} \qquad (\forall d \ge 1, \; \forall \lambda \in \mathbb{R}).$$
3. **Exact Biharmonic Ground-State Characterization at $\lambda = 0$ (Theorem 2):** At $\lambda = 0$, the sandwich collapses with **zero gap** for all $d \ge 1$:
   $$C_d^{\mathrm{opt}}(0) = 8d(d + 2),$$
   and the four-square identity gives a one-line proof that $u_*(x) = c(1 - |x|^2)^2$ is the **unique** (up to scaling) extremizer in $H_0^2(B^d)$.
4. **Explicit 1D Super-Refinement ($C_1^{\mathrm{opt}} \ge \frac{199}{10} = 19.9$) & Two-Radius Spherical Uncertainty Principle (Theorems 3–4):** Adding a third Hardy square ($n = 0, C_0 = 4$) with rational parameters $(a, \alpha, \beta, b_0) = (\frac{7}{3}, \frac{17}{3}, 2, \frac{1}{2})$ and an explicit Möbius sum-of-squares certificate proves $C_1^{\mathrm{opt}}(1) \in [19.9, 20.1475]$, beating $C_1^{\mathrm{BGQ}} = 3$ by **$6.633\times$** and closing the 1D gap to **1.23%**. Scaling Theorem 1 yields an explicit two-radius spherical-shell Fourier uncertainty principle for all $r_0 R < \frac{1}{2}\sqrt{(d+2)(d+6)}$.

---

## 2. Comparison Table ($\lambda = 1$, Unit Ball $B^d$)

| Dim $d$ | BGQ (`2611.34822`) | **Universal Theorem 1** $C_d^{\mathrm{new}}$ | **Refined 1D (Thm 3)** | Exact $R_0(d)$ ($u_*=(1-r^2)^2$) | 6-Basis RR Upper Bound | Uniform Gap $\frac{48}{(d+6)(d+8)}$ |
|---:|---:|---:|---:|---:|---:|---:|
| **$1$** | $3$ | $\frac{136}{7} \approx 19.4286$ ($6.48\times$) | **$\frac{199}{10} = 19.9$** ($6.63\times$) | $\frac{424}{21} \approx 20.1905$ | $20.1475$ | $\frac{16}{21} \approx 0.7619$ |
| **$2$** | $32$ | **$56$** ($+75.0\%$) | — | $\frac{283}{5} = 56.6000$ | $56.5289$ | $\frac{3}{5} = 0.6000$ |
| **$3$** | $88$ | **$\frac{328}{3} \approx 109.3333$** ($+24.2\%$) | — | $\frac{1208}{11} \approx 109.8182$ | $109.7317$ | $\frac{16}{33} \approx 0.4848$ |
| **$4$** | $160$ | **$\frac{896}{5} = 179.2000$** ($+12.0\%$) | — | $\frac{898}{5} = 179.6000$ | $179.5066$ | $\frac{2}{5} = 0.4000$ |
| **$5$** | $248$ | **$\frac{2920}{11} \approx 265.4545$** ($+7.0\%$) | — | $\frac{38008}{143} \approx 265.7902$ | $265.6951$ | $\frac{48}{143} \approx 0.3357$ |
| **$10$** | $928$ | **$940$** ($+12$) | — | $\frac{5641}{6} \approx 940.1667$ | $940.0891$ | $\frac{1}{6} \approx 0.1667$ |
| **$20$** | $3488$ | **$\frac{45440}{13} \approx 3495.3846$** ($+7.38$) | — | $\frac{318086}{91} \approx 3495.4505$ | $3495.4077$ | $\frac{6}{91} \approx 0.0659$ |
| **$50$** | $20768$ | **$\frac{145400}{7} \approx 20771.4286$** ($+3.43$) | — | $\frac{4216603}{203} \approx 20771.4433$ | $20771.4311$ | $\frac{3}{203} \approx 0.0148$ |

---

## 3. Main Results & Proofs

### Lemma A (Generalized Weighted Hardy Identity)
For every $d \ge 1$, $n \ge 0$, $C \in \mathbb{R}$, and real-valued $u \in C_c^\infty(B^d)$ (writing $r = |x|$ and $t = 1 - r^2$):
$$\int_{B^d} \frac{|\nabla u|^2}{t^n} \, dx \;-\; C d \int_{B^d} \frac{u^2}{t^{n+1}} \, dx \;-\; \bigl(2C(n+1) - C^2\bigr) \int_{B^d} \frac{r^2 u^2}{t^{n+2}} \, dx \;=\; \int_{B^d} \left|\frac{\nabla u}{t^{n/2}} + \frac{C x u}{t^{n/2+1}}\right|^2 dx \;\ge\; 0.$$

*Proof.* Expand the square on the right-hand side and integrate the cross term by parts:
$$2C \int_{B^d} \frac{u (x \cdot \nabla u)}{t^{n+1}} \, dx = C \int_{B^d} \frac{x \cdot \nabla(u^2)}{t^{n+1}} \, dx = -C \int_{B^d} \operatorname{div}\!\left(\frac{x}{t^{n+1}}\right) u^2 \, dx = -C d \int_{B^d} \frac{u^2}{t^{n+1}} \, dx - 2C(n+1) \int_{B^d} \frac{r^2 u^2}{t^{n+2}} \, dx.$$
Rearranging yields the exact identity. In particular:
- For $n = 1, C = 4$: $2C(n+1) - C^2 = 0$, recovering Barki–Gupta–Qiu's Lemma 1 ($\int |\nabla u|^2 / t \ge 4d \int u^2 / t^2$).
- For $n = 2, C = 4$: $2C(n+1) - C^2 = 8 > 0$, yielding the **critical boundary-singularity identity**:
  $$\int_{B^d} \frac{|\nabla u|^2}{t^2} \, dx = 4d \int_{B^d} \frac{u^2}{t^3} \, dx + 8 \int_{B^d} \frac{r^2 u^2}{t^4} \, dx + \int_{B^d} \left|\frac{\nabla u}{t} + \frac{4 x u}{t^2}\right|^2 dx.$$
Notice that the vector field $\nabla u + \frac{4xu}{1-r^2} = (1-r^2)^2 \nabla\bigl((1-r^2)^{-2} u\bigr)$ vanishes **identically** on $u_*(x) = (1-r^2)^2$ for **both** $n=1$ and $n=2$! $\square$

---

### Theorem 1 (Exact Four-Square Master Identity & Universal Helmholtz–Rellich Inequality)
Let $d \ge 1$, $\lambda \in \mathbb{R}$, and define the $\lambda$-independent rational constants
$$a = \frac{8(d+2)}{d+6}, \qquad b = \frac{4(d-2)(d+2)}{d+6}, \qquad c = \frac{8(3d+2)}{d+6},$$
$$\alpha = \frac{16(d+2)(3d+2)}{(d+6)^2} > 0, \qquad \beta = \frac{64(3d+2)}{(d+6)^2} > 0,$$
together with radial multipliers $f(r) = \frac{a}{1-r^2}$ and $g(r) = \frac{c}{(1-r^2)^2} + \frac{b}{1-r^2}$. Then for every real-valued $u \in C_c^\infty(B^d)$:
$$\begin{aligned}
\int_{B^d} |(\Delta + \lambda) u|^2 \, dx \;-\; &\frac{8d(d^2 + 8d + 12 - 4\lambda)}{d + 6} \int_{B^d} \frac{u^2}{(1 - r^2)^2} \, dx \\
&= \int_{B^d} \left|(\Delta + \lambda) u + f(r)(x \cdot \nabla u) + g(r) u\right|^2 dx \\
&\quad + \frac{32(d-2)(d+2)}{(d+6)^2} \int_{B^d} \frac{r^2 |\nabla u|^2 - |x \cdot \nabla u|^2}{(1 - r^2)^2} \, dx \\
&\quad + \alpha \int_{B^d} \left|\frac{\nabla u}{(1-r^2)^{1/2}} + \frac{4 x u}{(1-r^2)^{3/2}}\right|^2 dx \\
&\quad + \beta \int_{B^d} \left|\frac{\nabla u}{1-r^2} + \frac{4 x u}{(1-r^2)^2}\right|^2 dx \;\ge\; 0.
\end{aligned}$$
Consequently, for all $d \ge 1$, $\lambda \in \mathbb{R}$, and $u \in C_c^\infty(B^d)$,
$$\int_{B^d} |(\Delta + \lambda) u|^2 \, dx \;\ge\; \left(8d(d+2) - \frac{32 d}{d + 6}\lambda\right) \int_{B^d} \frac{|u|^2}{(1 - |x|^2)^2} \, dx.$$

*Proof.* Expanding $\int_{B^d} |(\Delta + \lambda) u + f(x\cdot\nabla u) + g u|^2 dx$ by integration by parts (the Helmholtz extension of Barki–Gupta–Qiu Lemma 2) yields
$$\begin{aligned}
\int_{B^d} |(\Delta + \lambda) u|^2 dx &= \int_{B^d} |(\Delta + \lambda) u + f(x\cdot\nabla u) + g u|^2 dx + \int_{B^d} w_0(r) |x\cdot\nabla u|^2 dx \\
&\quad + \int_{B^d} w_1(r) |\nabla u|^2 dx + \int_{B^d} w_2(r) u^2 dx,
\end{aligned}$$
where $w_0 = \frac{2f'}{r} - f^2$, $w_1 = (2-d)f - r f' + 2g$, and $w_2 = -g^2 + \lambda(r f' + d f - 2g) - \Delta g + r(fg)' + d f g$. Splitting $w_0 |x\cdot\nabla u|^2 = r^2 w_0 |\nabla u|^2 + (-w_0)(r^2 |\nabla u|^2 - |x\cdot\nabla u|^2)$:
1. **Angular term:** $-w_0(r) = \frac{a(a-4)}{t^2} = \frac{32(d-2)(d+2)}{(d+6)^2 t^2}$. For $d \ge 2$, $-w_0(r) \ge 0$ and $r^2|\nabla u|^2 - |x\cdot\nabla u|^2 \ge 0$ by Cauchy–Schwarz; for $d = 1$, $r^2|\nabla u|^2 - |x\cdot\nabla u|^2 \equiv 0$ identically! Hence the second integral is always $\ge 0$.
2. **Gradient weight:** Substituting $f = a/t$ and $g = c/t^2 + b/t$ gives exact partial fractions
   $$w_1(r) + r^2 w_0(r) = \frac{\beta}{t^2} + \frac{\alpha}{t}, \qquad \beta = 2c - a(a-2), \quad \alpha = a^2 - ad + 2b.$$
   For our choice of $(a, b, c)$, $\beta = (8-a)(a-2) = \frac{64(3d+2)}{(d+6)^2} > 0$ and $\alpha = (a-8)(a-d) + 16 = \frac{16(d+2)(3d+2)}{(d+6)^2} > 0$.
3. **Exact weight cancellation:** Applying Lemma A to $\alpha |\nabla u|^2 / t$ ($n=1, C=4$) and $\beta |\nabla u|^2 / t^2$ ($n=2, C=4$) adds $\alpha \frac{4d}{t^2} + \beta\left(\frac{4d}{t^3} + \frac{8(1-t)}{t^4}\right)$ to $w_2(r)$. Clearing $t^4 = (1-r^2)^4$ yields a degree-3 polynomial $P(t) = p_0 + p_1 t + p_2 t^2 + p_3 t^3$ with:
   - $p_0 = -\frac{1}{4}(a^2 - 6a + \beta)(a^2 - 10a + \beta + 16) = 0$ (since $\beta = (8-a)(a-2) = -a^2 + 10a - 16$),
   - $p_1 = 2(a-2)\bigl((a-8)(a-d) + 16 - \alpha\bigr) = 0$,
   - $p_3 = \lambda\bigl(a(d+6) - 8(d+2)\bigr) = 0$,
   - $p_2 = 8d^2 + 16d + 16\lambda - 6a\lambda = \frac{8d(d^2 + 8d + 12 - 4\lambda)}{d+6}$.
Thus $w_2(r) + \alpha\frac{4d}{t^2} + \beta\bigl(\frac{4d}{t^3} + \frac{8r^2}{t^4}\bigr) \equiv \frac{p_2}{t^2}$ **identically** on $B^d$, with zero remainder at $t^{-4}, t^{-3}, t^{-1}$. $\square$

---

### Theorem 2 (Exact Sandwich, Fourth-Order Sharpness, and Biharmonic Ground-State Uniqueness)
Let $C_d^{\mathrm{opt}}(\lambda) = \inf_{u \in C_c^\infty(B^d)\setminus\{0\}} \dfrac{\int_{B^d} |(\Delta + \lambda) u|^2 dx}{\int_{B^d} u^2 (1-|x|^2)^{-2} dx}$. For every $d \ge 1$ and $\lambda \in \mathbb{R}$,
$$\frac{8d(d^2 + 8d + 12 - 4\lambda)}{d + 6} \;\le\; C_d^{\mathrm{opt}}(\lambda) \;\le\; \frac{8d(d^2 + 8d + 12 - 4\lambda)}{d + 6} + \frac{48\lambda^2}{(d + 6)(d + 8)}.$$
In particular:
1. **(Fourth-order sharpness at $\lambda = 1$):** $C_d^{\mathrm{opt}}(1) = 8d^2 + 16d - 32 + \frac{192}{d} + O(d^{-2})$ as $d \to \infty$, with explicit uniform error $\le \frac{48}{(d+6)(d+8)}$.
2. **(Exact biharmonic constant & unique extremizer at $\lambda = 0$):** $C_d^{\mathrm{opt}}(0) = 8d(d+2)$ for every $d \ge 1$, attained uniquely (up to scalar multiples) in $H_0^2(B^d)$ by $u_*(x) = (1 - |x|^2)^2$.

*Proof.* Because $u_*(x) = (1-r^2)^2 \in H_0^2(B^d)$ satisfies $\nabla u_* + \frac{4x}{1-r^2} u_* \equiv 0$, $r^2|\nabla u_*|^2 - |x\cdot\nabla u_*|^2 \equiv 0$, and
$$\Delta u_* + f(x\cdot\nabla u_*) + g u_* = \bigl(8 - 4a + c\bigr) + \bigl(-4(d+2) + 4a + b\bigr)(1 - r^2) \equiv 0,$$
substituting $u_*$ into Theorem 1 (justified by $H_0^2(B^d)$-density of $C_c^\infty(B^d)$) kills the last three squares identically and leaves only $\lambda^2 \int_{B^d} (1-r^2)^4 dx$ in the first square! Therefore,
$$R(u_*; d, \lambda) - C_d^{\mathrm{new}}(\lambda) = \lambda^2 \frac{\int_0^1 r^{d-1}(1-r^2)^4 dr}{\int_0^1 r^{d-1}(1-r^2)^2 dr} = \lambda^2 \frac{\mathrm{B}(d/2, 5)}{\mathrm{B}(d/2, 3)} = \lambda^2 \frac{4 \cdot 3}{(d/2+3)(d/2+4)} = \frac{48\lambda^2}{(d+6)(d+8)}.$$
At $\lambda = 0$, the right-hand side vanishes, so $C_d^{\mathrm{opt}}(0) = 8d(d+2)$. If any $u \in H_0^2(B^d)$ achieves equality at $\lambda = 0$, the third (or fourth) square forces $\nabla\bigl((1-r^2)^{-2} u\bigr) = 0$ a.e. on the connected ball $B^d$, hence $u(x) = c(1-|x|^2)^2$. $\square$

---

### Theorem 3 (Explicit 1D Super-Refinement: $C_1^{\mathrm{opt}}(1) \ge \frac{199}{10} = 19.9$)
For every $u \in C_c^\infty(-1, 1)$,
$$\int_{-1}^1 |u'' + u|^2 \, dx \;\ge\; \frac{199}{10} \int_{-1}^1 \frac{|u|^2}{(1 - x^2)^2} \, dx,$$
improving Barki–Gupta–Qiu's $C_1^{\mathrm{BGQ}} = 3$ by a factor of **$6.633\times$** and sandwiching $C_1^{\mathrm{opt}}(1) \in [19.9, 20.1475]$ (gap $1.23\%$).

*Proof.* Set $d = 1, \lambda = 1$, $a = \frac{7}{3}$, $\alpha = \frac{17}{3}$, $\beta = 2$, and add a constant shift $b_0 = \frac{1}{2}$ to $g(x)$:
$$f(x) = \frac{7}{3(1-x^2)}, \qquad g(x) = \frac{25}{18(1-x^2)^2} + \frac{23}{18(1-x^2)} + \frac{1}{2}.$$
Then $w_1(x) + x^2 w_0(x) = \frac{2}{t^2} + \frac{17/3}{t} + 1$. Applying Lemma A with $C = 4$ to all three gradient terms ($n = 0, 1, 2$) yields a total $L^2$-weight $W_1(t) = P_1(t) / t^4$ with
$$P_1(t) = -\frac{5}{4} t^4 + \frac{14}{3} t^3 + \frac{4727}{324} t^2 + \frac{140}{81} t + \frac{59}{324}.$$
Under the bijection $t = \frac{1}{1+u}$ ($u \in [0, \infty) \leftrightarrow t \in (0, 1]$),
$$1620 (1 + u)^4 \left(P_1\!\left(\frac{1}{1+u}\right) - \frac{199}{10(1+u)^2}\right) = 295 u^4 + 3980 u^3 + 1567 u^2 - 66 u + 27 = 295 u^4 + 3980 u^3 + 1518 u^2 + (7u - 5)^2 + 4u + 2 > 0$$
for every $u \ge 0$. Hence $W_1(t) > \frac{199}{10 t^2}$ pointwise on $t \in (0, 1]$. $\square$

---

### Theorem 4 (Two-Radius Spherical-Shell Fourier Uncertainty Principle)
Let $d \ge 1$, $r_0 > 0$, $R \ge 0$ satisfy the subcritical shell-product bound $r_0 R < \frac{1}{2}\sqrt{(d+2)(d+6)}$. With Fourier convention $\widehat{u}(\xi) = (2\pi)^{-d/2}\int_{\mathbb{R}^d} e^{-i x\cdot\xi} u(x) dx$ (so $\widehat{\Delta u}(\xi) = -|\xi|^2 \widehat{u}(\xi)$), every $u \in C_c^\infty(B_{r_0}^d)$ satisfies
$$\left(\int_{B_{r_0}^d} |u(x)|^2 \, dx\right)^2 \;\le\; \frac{d + 6}{8d\bigl(d^2 + 8d + 12 - 4(r_0 R)^2\bigr)} \left(\int_{B_{r_0}^d} (r_0^2 - |x|^2)^2 |u(x)|^2 \, dx\right)\left(\int_{\mathbb{R}^d} (|\xi|^2 - R^2)^2 |\widehat{u}(\xi)|^2 \, d\xi\right).$$

*Proof.* Set $v(y) = u(r_0 y) \in C_c^\infty(B^d)$ and $\lambda = (r_0 R)^2$. By scaling, $\int_{B^d} |(\Delta + \lambda) v|^2 dy = r_0^{4-d} \int_{B_{r_0}^d} |(\Delta + R^2) u|^2 dx = r_0^{4-d} \int_{\mathbb{R}^d} (|\xi|^2 - R^2)^2 |\widehat{u}(\xi)|^2 d\xi$ (Plancherel), while $\int_{B^d} |v|^2 (1-|y|^2)^{-2} dy = r_0^{4-d} \int_{B_{r_0}^d} |u|^2 (r_0^2 - |x|^2)^{-2} dx$. Applying Theorem 1 and Cauchy–Schwarz completes the proof. (At $d = 1, r_0 = R = 1$, Theorem 3 sharpens the prefactor further from $\frac{7}{136}$ to $\frac{10}{199}$, vs Barki–Gupta–Qiu's $\frac{1}{3}$.) $\square$

---

## 4. Verification & Reproducibility

- **Lean 4.36.0 Formal Proof:** [`lean/SphericalRellichSharp.lean`](lean/SphericalRellichSharp.lean) compiles cleanly with `lean -DwarningAsError=true` (`0 errors`, `0 warnings`, `0 sorry`, `0 Classical.choice`), certifying the cleared-denominator polynomial identities for $p_0, p_1, p_2, p_3$, all-dimension strict dominance over Barki–Gupta–Qiu, exact fourth-order sandwich identity $R_0(d,\lambda) - C_d^{\mathrm{new}}(\lambda) = \frac{48\lambda^2}{(d+6)(d+8)}$, exact $\lambda=0$ biharmonic ground-state vanishing, and the 1D $C_1 \ge \frac{199}{10}$ Möbius sum-of-squares certificate.
- **Exact-$\mathbb{Q}$ Pure-Stdlib Verifier:** [`src/verify_spherical_rellich.py`](src/verify_spherical_rellich.py) generates [`certs/spherical_rellich_certs.json`](certs/spherical_rellich_certs.json) with zero floating-point arithmetic (`fractions.Fraction` only), verifying the full divergence identity from first principles via exact symbolic differentiation, exact Beta-integral Rayleigh quotients, and SHA-256 checksums.
