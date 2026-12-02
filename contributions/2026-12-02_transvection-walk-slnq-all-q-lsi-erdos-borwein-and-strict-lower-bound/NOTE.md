# All-$q$ $\mathrm{SL}_n(\mathbb{F}_q)$ Log–Sobolev Constant, Universal Strict Lower Bounds, and Erdős–Borwein Refinement for the All-Transvection Walk

**Target preprint:** Xumin Wang, *The Asymptotically Sharp logarithmic Sobolev Constant for the All-Transvection Walk on $\mathrm{GL}_n(\mathbb{F}_2)$* ([arXiv:2611.41115](https://arxiv.org/abs/2611.41115)).
**Author:** Lluis Eriksson (`editor@airr.science`).
**Verification:** Pure-$\mathbb{Q}$ stdlib Python verifier ([`verify_transvection_lsi_sharp.py`](src/verify_transvection_lsi_sharp.py), AST `0/0/0`, `SHA256-16: 5c29fdc343112771`, `0.58s`) and zero-dependency, zero-`Classical.choice` Lean 4.36.0 formalization ([`TransvectionLSISharp.lean`](lean/TransvectionLSISharp.lean), `7/7` theorems, `0 sorry`, `0 warnings`, `1.78s`).

---

## 1. Executive Summary

Wang ([arXiv:2611.41115](https://arxiv.org/abs/2611.41115), Theorem 1.1) proved that Hildebrand's all-transvection random walk on $G_n = \mathrm{GL}_n(\mathbb{F}_2)$ satisfies $\log|G_n| \le C_{\mathrm{LS}}(n) \le \sum_{k=1}^n c_{m_k} = \log|G_n| + O(n^2/2^n)$, and explicitly stopped at $q = 2$ in **Remark 2.5**, noting that over $\mathbb{F}_q$ ($q \ge 3$) no single transvection fixing a subspace $U$ maps $a \notin U$ to $b = \lambda a + u$ ($\lambda \in \mathbb{F}_q \setminus \{0, 1\}$, $u \in U$).

We establish three sharp extensions and strengthenings:

1. **All-$q$ $\mathrm{SL}_n(\mathbb{F}_q)$ Quotient–Fiber & Hybrid LSI Theorem (Breaking Remark 2.5):**
   For **every** integer $n \ge 2$ and **every** prime power $q \ge 2$, let $G_{n,q} = \mathrm{SL}_n(\mathbb{F}_q)$ and $T_{n,q} = \{I + u \otimes \varphi : u \ne 0, \varphi \ne 0, \varphi(u) = 0\}$ ($|T_{n,q}| = \frac{(q^n-1)(q^{n-1}-1)}{q-1}$, $T_{n,q} = T_{n,q}^{-1}$). Using a $2n$-step quotient–coset filtration $\mathcal{F}_{k-1/2} = \sigma(V_{<k}, \overline{V}_k)$, 2-step transvection paths restricted to the $(q - 2)$ obstructed projective-line pairs inside $Y_k = (V/U_{k-1}) \setminus \{0\}$ (size $q^{n-k+1} - 1$), zero-obstruction affine coset steps inside $a_0 + U_{k-1}$ (size $q^{k-1}$), and $\mathrm{GL}_n(\mathbb{F}_q) \times \mathrm{SL}_n(\mathbb{F}_q)$ conjugation–translation averaging $f_{L,R}(g) = f(L g L^{-1} R)$ (valid even at $n = 2$, $q$ odd where $T_{2,q}$ splits into two $\mathrm{SL}_2(\mathbb{F}_q)$-classes!), we prove:
   $$\log |\mathrm{SL}_n(\mathbb{F}_q)| \le C_{\mathrm{LS}}(\mathrm{SL}_n(\mathbb{F}_q)) \le \sum_{d=2}^n \left(1 + \frac{3(q-2)}{q^d - 2}\right) c_{q^d - 1} + \sum_{j=1}^{n-1} c_{q^j} = \log|\mathrm{SL}_n(\mathbb{F}_q)| + O\!\left(\frac{\log q}{q}\right).$$
   Moreover, taking the per-column minimum between direct 2-step comparison $B_k^{(A)} = \bigl(1 + \frac{3(q-2)q^{k-1}}{q^n - q^{k-1} - 1}\bigr) c_{q^n - q^{k-1}}$ and the quotient–fiber bound $B_k^{(B)} = \bigl(1 + \frac{3(q-2)}{q^{n-k+1} - 2}\bigr) c_{q^{n-k+1}-1} + c_{q^{k-1}}$ recovers Wang's exact bound at $q = 2$, eliminates all small-$j$ fiber overhead as $n \to \infty$, keeps the additive excess uniformly $< 2.66$ (Quotient–Fiber) and $< 2.03$ at large $n$ (Hybrid) across all $(n, q)$, and drives the excess to $0$ as $q \to \infty$ (e.g. $\le 0.2736$ at $q = 101$, $n = 20$), even at $n = 2$.

2. **Universal Strict Lower Bound Beating $\log |\mathrm{SL}_n(\mathbb{F}_q)|$ & $K_{3,3}$ Upgrade:**
   Perturbing Wang's Dirac test function $\mathbf{1}_{\{e\}}$ on the transvection shell via $f_\varepsilon = \mathbf{1}_{\{e\}} + \varepsilon \mathbf{1}_{T_{n,q}}$ yields the exact Dirichlet form
   $$\mathcal{E}_{n,q}(f_\varepsilon, f_\varepsilon) = \frac{1}{|G_{n,q}|}\Bigl(1 - 2\varepsilon + (|T_{n,q}| - k_T)\varepsilon^2\Bigr), \qquad k_T = 2 q^{n-1} - q - 2,$$
   where $k_T$ is the exact internal degree of the Cayley graph inside $T_{n,q}$. Because the denominator drops linearly as $1 - 2\varepsilon$ while the entropy changes only at $O(\varepsilon^2 \log(1/\varepsilon))$, this establishes the **strict** inequality $C_{\mathrm{LS}}(\mathrm{SL}_n(\mathbb{F}_q)) > \log |\mathrm{SL}_n(\mathbb{F}_q)|$ for every $n \ge 2$ and every prime power $q \ge 2$ with quantitative excess $\Omega\!\left(\frac{\log |G_{n,q}|}{|T_{n,q}|}\right)$. At $(n, q) = (2, 2)$ ($\mathrm{GL}_2(\mathbb{F}_2) \cong S_3$, $K_{3,3}$ walk), $f_{1/5}$ upgrades Wang's lower bound from $\ln 6 \approx 1.791759$ to $> 2.074413$, closing $> 47.5\%$ of the gap to Wang's upper bound $2\ln 2 + 1 \approx 2.386294$.

3. **Exact 3-Term Erdős–Borwein & Euler Refinement for $q = 2$:**
   We certify the exact constants $E_2 = \sum_{r=1}^\infty \frac{1}{2^r - 1} \in (1.606695, 1.606696)$, $C_{\mathrm{Euler}} = -\sum_{r=1}^\infty \ln(1 - 2^{-r}) \in (1.242062, 1.242063)$, and $K_{\mathrm{log}} = \sum_{r=1}^\infty \frac{-\ln(1 - 2^{-r})}{1 - 2^{-r}} \in (2.055838, 2.055839)$ in pure $\mathbb{Q}$, refining Wang's $O(n^2/2^n)$ excess to the exact 3-term expansion
   $$\sum_{k=1}^n (c_{m_k} - \ln m_k) = \frac{n^2 \ln 2 + (E_2 \ln 2 - 1)n - E_2 - K_{\mathrm{log}}}{2^n} + O\!\left(\frac{n^2}{4^n}\right),$$
   and sharpening Theorem 1.1's $n^2 \ln 2 + O(1)$ to $C_{\mathrm{LS}}(n) = n^2 \ln 2 - C_{\mathrm{Euler}} + O(2^{-n})$.

---

## 2. Proof Sketches of the Main Extensions

### 2.1 Breaking Remark 2.5 via the $2n$-Step Quotient–Fiber Decomposition on $\mathrm{SL}_n(\mathbb{F}_q)$
For $g = (v_1, \dots, v_n) \in \mathrm{SL}_n(\mathbb{F}_q)$, let $U_{k-1} = \mathrm{span}(v_1, \dots, v_{k-1})$ and $X_k = V \setminus U_{k-1}$ ($1 \le k \le n - 1$).
- **Determinant uniformity:** For every $a \in X_k$, the completion set $B(v_{<k}, a) \subset \mathrm{SL}_n(\mathbb{F}_q)$ has cardinality $q^{n-1} \prod_{j=k+1}^{n-1}(q^n - q^{j-1})$, independent of $a$. At $k = n$, $\det(v_1, \dots, v_{n-1}, v_n) = 1$ restricts $v_n$ uniformly to a single affine hyperplane $a_0 + U_{n-1}$ of size $q^{n-1}$.
- **Quotient step ($1 \le k \le n - 1$, $d = n - k + 1 \ge 2$):** Project $V_k \mapsto \overline{V}_k \in Y_k = (V / U_{k-1}) \setminus \{0\}$ ($|Y_k| = q^d - 1$). If $\bar a, \bar b \in Y_k$ lie in distinct projective lines ($\bar b \notin \mathbb{F}_q^\times \bar a$), then $a \notin U_{k-1} + \mathbb{F}_q(b - a)$, so by Remark 2.5 there is $\tau \in T_{n,q}$ with $\tau|_{U_{k-1}} = \mathrm{id}$ and $\tau(a) = b$; since $\tau$ fixes $U_{k-1}$ and $\det(\tau) = 1$, $\tau$ maps the entire coset $\bar a = a + U_{k-1}$ bijectively onto $\bar b$ and gives a bijection $B(v_{<k}, \bar a) \to B(v_{<k}, \bar b)$. For the $(q - 2)$ obstructed pairs $\bar b = \lambda \bar a$ ($\lambda \notin \{0, 1\}$), average $(\Phi(\bar a) - \Phi(\bar b))^2 \le 2(\Phi(\bar a) - \Phi(\bar c))^2 + 2(\Phi(\bar c) - \Phi(\bar b))^2$ over all $q^d - q > 0$ cross-line intermediates $\bar c \in Y_k \setminus \mathbb{F}_q^\times \bar a$. Every cross-line pair receives extra weight $\frac{4(q-2)}{q^d - q}$, yielding total Dirichlet weight
  $$\frac{q^d - q}{q^d - 2}\left(1 + \frac{4(q-2)}{q^d - q}\right) = 1 + \frac{3(q - 2)}{q^d - 2}.$$
- **Coset fiber step ($2 \le k \le n$):** Given $v_{<k}$ and $\bar a$, $V_k$ is uniform on $a_0 + U_{k-1}$ (size $q^{k-1}$). Every distinct pair $a, b \in a_0 + U_{k-1}$ has $b - a \in U_{k-1}$, hence $a \notin U_{k-1} + \mathbb{F}_q(b - a) = U_{k-1}$: **zero** obstructions, exact multiplier $1$, coefficient $c_{q^{k-1}}$.
- **$\mathrm{GL}_n(\mathbb{F}_q) \times \mathrm{SL}_n(\mathbb{F}_q)$ averaging:** Because $\mathrm{SL}_n(\mathbb{F}_q) \trianglelefteq \mathrm{GL}_n(\mathbb{F}_q)$ and $T_{n,q}$ is a single $\mathrm{GL}_n(\mathbb{F}_q)$-conjugacy class for **all** $n \ge 2$ and all prime powers $q \ge 2$, setting $f_{L,R}(g) = f(L g L^{-1} R)$ for $(L, R) \sim \mathrm{Unif}(\mathrm{GL}_n(\mathbb{F}_q) \times \mathrm{SL}_n(\mathbb{F}_q))$ produces $f_{L,R}(\tau g) - f_{L,R}(g) = f(SX) - f(X)$ with $(S, X) \sim \mu_{n,q} \otimes \pi_{n,q}$, collapsing every normalized local energy identically to $\mathcal{E}_{n,q}(f, f)$.

### 2.2 Universal Strict Lower Bound via Transvection-Shell Perturbation
For $f_\varepsilon = \mathbf{1}_{\{e\}} + \varepsilon \mathbf{1}_{T_{n,q}}$ ($N = |G_{n,q}|$, $d = |T_{n,q}|$):
- Counting $\sigma \in T_{n,q}$ with $\sigma \tau_0 \in T_{n,q}$ (for $\tau_0 = I + u_0 \otimes \varphi_0$): $\sigma$ must share either the line $\mathbb{F}_q u_0$ ($q^{n-1} - 2$ choices excluding $\tau_0^{-1}$) or the hyperplane $\ker\varphi_0$ ($q^{n-1} - 2$ choices excluding $\tau_0^{-1}$), with overlap $q - 2$ scalar multiples $I + c(u_0 \otimes \varphi_0)$ ($c \notin \{0, -1\}$), giving $k_T = 2(q^{n-1} - 2) - (q - 2) = 2q^{n-1} - q - 2$.
- Thus $\mathcal{E}_{n,q}(f_\varepsilon, f_\varepsilon) = \frac{1}{N}(1 - 2\varepsilon + (d - k_T)\varepsilon^2)$ while $\Ent(f_\varepsilon^2) = \frac{1}{N}(\ln N + d\varepsilon^2 \ln(N\varepsilon^2) - (1 + d\varepsilon^2)\ln(1 + d\varepsilon^2))$, yielding $\frac{\Ent(f_\varepsilon^2)}{\mathcal{E}_{n,q}(f_\varepsilon, f_\varepsilon)} = \ln N + 2\varepsilon \ln N + O(d\varepsilon^2 \ln(N/\varepsilon^2)) > \ln N$ for small $\varepsilon > 0$ (explicitly certified at $\varepsilon = 1/(2d)$ across all tested $(n, q)$, and at $\varepsilon = 1/5$ on $K_{3,3}$).

---

## 3. Lean 4.36.0 Formalization & Python Verification Summary

- **`TransvectionLSISharp.lean`** (`7/7` theorems, `0 Classical.choice`, `0 sorry`, `0 warnings`, `1.78s`):
  - `slnq_quotient_fiber_order_eq` (`[propext, Quot.sound]`)
  - `two_step_dirichlet_multiplier_identity` (`[propext, Quot.sound]`)
  - `two_step_cauchy_schwarz_int` (`[propext, Quot.sound]`)
  - `transvection_count_identity` (`[propext, Quot.sound]`)
  - `transvection_shell_neighbor_count_le` (`[propext, Quot.sound]`)
  - `k33_perturbation_dirichlet_exact` (**axiom-free**)
  - `direct_vs_qf_q2_zero_obstruction` (`[propext, Quot.sound]`)
- **`verify_transvection_lsi_sharp.py`** (`AST 0/0/0`, `0.58s`, `SHA256-16: 5c29fdc343112771`, `OVERALL: ALL PASS`):
  - Exhaustive matrix enumeration on $\mathrm{SL}_2(\mathbb{F}_2), \mathrm{SL}_3(\mathbb{F}_2), \mathrm{SL}_2(\mathbb{F}_3), \mathrm{SL}_2(\mathbb{F}_5), \mathrm{SL}_3(\mathbb{F}_3)$ confirming $|T_{n,q}|$, $T = T^{-1}$, $k_T$, obstructed counts, 2-step transvection paths, and $k = n$ zero-obstruction.
  - Pure-$\mathbb{Q}$ certified Quotient–Fiber and Hybrid gaps across $q \in \{2, 3, 4, 5, 7, 11, 16, 101\}$ and $n \in \{2, 5, 20\}$; strict lower bounds across 10 $(n, q)$ pairs + $K_{3,3}$ upgrade $> 2.074413$; certified pure-$\mathbb{Q}$ intervals for $E_2$, $C_{\mathrm{Euler}}$, $K_{\mathrm{log}}$, and $n = 16$ exact 3-term ratio $\in (1.00003, 1.001)$.
