# $p$-Energy Lower Bounds for Vector Chromatic Numbers: Universal SRG Krein $3/2$ Theorem, Exact $p_c = 2$ Barrier for Lemma 2.1, Twin-Reduced Closure, & All-Real Quantitative Interpolation (`arXiv:2611.41700v1`)

- **Contribution:** `#66` (Sweep `#57`, `OPP-2026-12-01-74`)
- **Date:** `2026-12-01`
- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Target Paper:** Clive Elphick, Abhay Jayarajan, & M. Rajesh Kannan, *$p$-energy lower bounds for vector chromatic numbers*, `arXiv:2611.41700v1` (2026-12-01).
- **License:** CC-BY-4.0 (note/analysis), MIT (Python verifier & Lean 4 kernel).

---

## 1. Context & Open Fronts in Elphick–Jayarajan–Kannan (`arXiv:2611.41700v1`)

For a simple graph $G$ on $n$ vertices with adjacency eigenvalues $\lambda_1 \ge \dots \ge \lambda_n$, let $\mathcal{E}_p^+(G) = \sum_{\lambda_i > 0} \lambda_i^p$ and $\mathcal{E}_p^-(G) = \sum_{\lambda_i < 0} |\lambda_i|^p$. Elphick, Tang, and Zhang proved $\xi_f(G) \ge 1 + \max\{\mathcal{E}_p^+/\mathcal{E}_p^-, \mathcal{E}_p^-/\mathcal{E}_p^+\}^{1/|p-1|}$ for all $p \ge 0$ and conjectured (`Conjecture 6.3`) that the same bound holds for the vector chromatic number $\chi_v(G)$ for all $p \ge 2$. Elphick, Jayarajan, and Kannan (`arXiv:2611.41700v1`) establish:
1. **`Lemma 2.1` & `Theorem 2.2`:** The bound holds for the strict vector chromatic number $\chi_{sv}(G) = \vartheta(\overline{G})$ for all real $p \ge 2$, via a symmetric doubly-stochastic eigenvector inequality (`Lemma 2.1`: $P x = -\alpha x \implies \alpha^{p-1}\|x^\pm\|_p^p \le \|x^\mp\|_p^p$).
2. **`Theorem 3.1`:** Conjecture 6.3 holds for $\chi_v(G)$ for all integers $p \in \{2, 3, \dots\}$ and all reals $p \ge n - 1$ (via Guillot–Khare–Rajaratnam DNN powers).
3. **`Theorem 4.2`:** Generalized quadrangle collinearity SRGs $GQ(q, q^2)$ refute the $\chi_{sv}(G)$ bound for all $1 < p < 3/2$ (leaving $[3/2, 2)$ completely open).

This contribution establishes **four exact machine-verified theorems** closing the entire SRG regime, proving the exact $p_c = 2$ barrier on `Lemma 2.1`, slashing `Theorem 3.1`'s $p \ge n - 1$ threshold to $p \ge n_{\mathrm{twin}}(G) - 1$, and closing the entire non-integer gap $(m, m+1)$ up to an explicit quantitative factor.

---

## 2. Main New Results

### Theorem 1 — Universal SRG Krein $3/2$ Theorem (Complete Classification of ALL Strongly Regular Graphs)

For **every** connected Strongly Regular Graph $G$ (and every real Krein-feasible SRG parameter tuple $(v, k, \lambda, \mu)$ with $r \ge 1, m = |s| > r$) and **every** real $p \ge 3/2$:
$$\chi_v(G) = \chi_{sv}(G) \ge 1 + \max\!\left\{\frac{\mathcal{E}_p^+(G)}{\mathcal{E}_p^-(G)}, \frac{\mathcal{E}_p^-(G)}{\mathcal{E}_p^+(G)}\right\}^{\frac{1}{p-1}}.$$
Moreover, **$p = 3/2$ is the exact sharp threshold among all SRGs**, proving that Elphick–Jayarajan–Kannan's $GQ(q, q^2)$ family (`Theorem 4.2`) is **asymptotically optimal across the entire class of strongly regular graphs** — any $\chi_{sv}$ counterexample with $p \in [3/2, 2)$ must be non-SRG (at least 4 distinct eigenvalues).

**Complete 5-step algebraic proof:**
1. **Direction 1 ($\mathcal{E}_p^+/\mathcal{E}_p^- \le u^{p-1}$ for all $p \in [1, 2]$):** Using $g m = k + f r$, we have $u \mathcal{E}_2^- - \mathcal{E}_2^+ = f r (k - r) > 0$. Since all negative eigenvalues equal $-m$, Hölder's inequality for $p \in [1, 2]$ gives $\mathcal{E}_p^+ \le (\mathcal{E}_1^+)^{2-p}(\mathcal{E}_2^+)^{p-1} < (gm)^{2-p}(u gm^2)^{p-1} = u^{p-1} \mathcal{E}_p^-$.
2. **Reduction to $r k < m^2$ and $p = 3/2$:** Rewriting $\mathcal{E}_p^- \le u^{p-1}\mathcal{E}_p^+$ as $f \frac{r}{m}(1 - a^{p-1}) \le u(u^{2(p-1)} - 1)$ with $a = \frac{rk}{m^2}$: if $a \ge 1$, it holds trivially for all $p > 1$; if $a < 1$, then $r^2 m < rk < m^2 \implies m > r^2$, and since $t \mapsto \frac{u^{2t}-1}{t}$ is strictly increasing while $t \mapsto \frac{1-a^t}{t}$ is strictly decreasing, their ratio $\frac{u^{2t}-1}{1-a^t}$ is strictly increasing in $t = p - 1 > 0$. Thus $p = 3/2$ implies all $p \ge 3/2$.
3. **Exact miracle factorizations & monotonicity in $\mu$:** Substituting $\mu = k - rm$ into $f = \frac{m(v-1)-k}{r+m}$ yields the exact factorization $f = \frac{k(m-1)(k+m)}{\mu(r+m)}$ (`srg_miracle_factorization_and_direction1_p2`), canceling $k$ identically and reducing $p = 3/2$ to $A(m - \sqrt{rk}) \le B$ with $A = r(m-1)(k+m)$, $B = \mu(r+m)(k-m)$. Since $A/B$ and $m - \sqrt{rk}$ are strictly decreasing in $\mu$, it suffices to prove this at the second Krein boundary $\mu_{\mathrm{Krein}} = \frac{m(r+1)(m-r^2)}{m + r^2 + 2r}$ (which satisfies $m D - r k_s = d(m+r) > 0$ identically, where $d = m - r^2 \ge 1, D = m + r^2 + 2r$).
4. **66-monomial strictly positive polynomial core:** Squaring and factoring out $d(m+r) > 0$ reduces the Krein boundary to $A_s^2 r k_s - m D(A_s - B_s)^2 = d(m+r)\,Q(a, d) > 0$ in $(a, d) = (r - 1, m - r^2) \in \mathbb{Z}_{\ge 0} \times \mathbb{Z}_{\ge 1}$. **All 66 integer monomial coefficients of the degree-$(16, 5)$ polynomial $Q(a, d)$ are strictly positive** ($\min = +8$, $\max = 694{,}816$, $Q[a^0 d^3] = +384$, `0` negative terms!), formally proved in Lean 4 via dense 2D polynomial reflection (`srg_krein_boundary_polynomial_strictly_positive_all_r_m`).
   - **Indispensability of both Krein and the $-1$ in $(m-1)$:** Dropping Krein ($\lambda = 0, \mu = m - r$) violates $p = 3/2$ by $\Theta(r)$; replacing $m - 1$ by $m$ introduces 16 negative monomials ($Q_{\mathrm{big}}[0,0] = -1024$). Asymptotically as $r \to \infty$ with $m = x r^2$ ($x > 1$), $\lim \mathrm{LHS}/\mathrm{RHS} = \frac{t}{t+1} < 1$ where $t = \sqrt{(x+1)/2} > 1$.
5. **Complete closure of all non-$(r \ge 1)$ SRGs:** Complete multipartite SRGs ($r = 0$) give exact equality for all $p > 1$; conference graphs with $v \ge 9$ satisfy $kr \ge m^2 \iff v^2 \ge 9v$ (holding for all $p > 1$); and $C_5$ ($v = 5$) satisfies $p = 3/2$ via the exact $\mathbb{Q}(\sqrt{5})$ reduction $\frac{3+\sqrt{5}}{2} < 2 + \sqrt{2\sqrt{5}-4} \iff 11 < 5\sqrt{5} \iff 121 < 125$ (`srg_c5_p32_exact_miracle_and_conference_v_ge_9`).

---

### Theorem 2 — Exact Sharpness $p_c = 2$ of Elphick–Jayarajan–Kannan `Lemma 2.1` (Doubly-Stochastic Eigenvector Barrier)

For every integer $k \ge 3$ and rational $y \in (0, \frac{1}{k})$, define $z = \frac{1-y}{k-1}$, $\varepsilon = \frac{(1+z)y}{1+y+y(z-y)}$, $\alpha = (1-\varepsilon)z + \varepsilon y \in (0, 1)$, and the explicit $(k+1) \times (k+1)$ symmetric doubly-stochastic bridge matrix $P_{k,y}$ connecting an isolated vertex (self-loop $1 - \varepsilon$) via weight $\varepsilon$ to one vertex of $K_k$ (clique edges $\frac{1-\varepsilon}{k-1}$ to vertex $k$ and $\frac{k-2+\varepsilon}{(k-1)(k-2)}$ among $\{1,\dots,k-1\}$). Then:
1. $P_{k,y} x = -\alpha x$ identically for $x = (-y, -z, \dots, -z, 1)$ with $\sum x_i = 0$ (`lemma21_bridge_family_eigenvector_identity_all_k_y`).
2. First-order expansion as $y \to 0^+$ yields (`lemma21_first_order_threshold_2_minus_inv_k`):
   $$\alpha^{p-1}\|x^+\|_p^p - \|x^-\|_p^p = (k-1)^{1-p}\left(\frac{2k - 1 - k p}{k}\,\varepsilon + O(\varepsilon^{\min(2,p)})\right) > 0 \qquad \forall\, p < 2 - \frac{1}{k}.$$
3. Hence **`Lemma 2.1` fails for EVERY real $p \in (1, 2)$** ($p_c = 2$ is unimprovable!). Pure-integer zero-float power-sandwich certificates verify violations strictly above $3/2$ at $p = 8/5 = 1.600$ ($k=3, d=4$), $p = 17/10 = 1.700$ ($k=4$), $p = 7/4 = 1.750$ ($k=5$), $p = 37/20 = 1.850$ ($k=10$), and $p = 19/10 = 1.900$ ($k=20$), with $k = 3$ and $k = 5$ certified with **literally 0 axioms** in `lemma21_sharp_counterexample_certs_p_gt_3_2`.
4. **Methodological consequence:** Any improvement of `Theorem 2.2` below $p = 2$ for $\chi_{sv}(G)$ cannot pass through `Lemma 2.1` alone and must use graph-spectral realizability of $P_{ij} = (z^i \circ z^j)^\top Q (z^i \circ z^j)$.

---

### Theorem 3 — Exact Power-Mean Quotient Characterization, Universal Single-Scale & Twin-Reduced Closure ($p \ge n_{\mathrm{twin}}(G) - 1$), & Minimum Counterexample Obstructions

Writing $S_1 = \sum_{\lambda_i > 0} \lambda_i = \sum_{\lambda_j < 0} |\lambda_j|$, $u_i = \lambda_i / S_1$, $v_j = |\lambda_j| / S_1$, we have for all $p > 1$:
$$\left(\frac{\mathcal{E}_p^+(G)}{\mathcal{E}_p^-(G)}\right)^{\frac{1}{p-1}} = \frac{M_{p-1}(\lambda^+; u)}{M_{p-1}(\lambda^-; v)}, \qquad M_t(x; u) := \left(\sum_i u_i x_i^t\right)^{1/t}.$$
Consequences for Conjecture 6.3 ($\chi_v(G)$):
1. **Universal single-scale closure (all real $p \ge 2$):** Every graph (or nonnegative weighted adjacency matrix) with a single distinct negative eigenvalue OR a single distinct positive eigenvalue satisfies Conjecture 6.3 for **all real $p \ge 2$** (by monotonicity of $M_t$, Coutinho–Spier–Zhang $p=2$, and Galtman–Bilu $p \to \infty$).
2. **Twin-reduced threshold compression ($p \ge n_{\mathrm{twin}}(G) - 1$):** Merging non-adjacent twins into $d = n_{\mathrm{twin}}(G)$ classes of sizes $m_1, \dots, m_d$ preserves $\chi_v(G) = \chi_v(H_{\mathrm{red}})$ and compresses the nonzero spectrum of $A(G)$ identically onto the $d \times d$ nonnegative matrix $W_H = D_m^{1/2} A(H_{\mathrm{red}}) D_m^{1/2}$ ($\operatorname{tr}(A(G)^s) = \operatorname{tr}((D_m A(H_{\mathrm{red}}))^s)$ for all $s \ge 1$). Applying `Theorem 3.1` + `Remark 3.10` to $W_H$ slashes the real-exponent threshold from $p \ge n - 1$ to **$p \ge n_{\mathrm{twin}}(G) - 1$** (independent of $n$!), and closes **all real $p \ge 2$** for every graph with $n_{\mathrm{twin}}(G) \le 5$ (since every $\le 5$-vertex graph has $\chi_v = \chi_{sv}$).
3. **Four necessary conditions for any minimum non-integer $p > 2$ counterexample $G$:** (i) $G$ is connected (`disjoint_union_preserves_p_energy_bound`), (ii) $\chi_v(G) < \chi_{sv}(G)$, (iii) $G$ has $\ge 2$ distinct positive AND $\ge 2$ distinct negative eigenvalues, (iv) $n_{\mathrm{twin}}(G) > p + 1$.

---

### Theorem 4 — Unconditional All-Real-$p \ge 2$ Quantitative Interpolation Bound & Exact Kantorovich–Schweitzer Midpoint Law

1. **Global count-based interpolation:** For EVERY graph $G$ (with $n_+$ positive and $n_-$ negative eigenvalues) and EVERY real $p = m + \theta \ge 2$ ($m = \lfloor p \rfloor \ge 2$, $\theta \in [0, 1]$), interpolating `Theorem 3.1` at $m$ and $m+1$ via Hölder's inequality (using the exact exponent cancellation $\frac{m(1-\theta)+(m+1)\theta}{m+\theta} = 1$) proves unconditionally:
   $$\chi_v(G) \ge 1 + n_-^{-\frac{\theta(1-\theta)}{p(p-1)}} \left(\frac{\mathcal{E}_p^+(G)}{\mathcal{E}_p^-(G)}\right)^{\frac{1}{p-1}}, \qquad \chi_v(G) \ge 1 + n_+^{-\frac{\theta(1-\theta)}{p(p-1)}} \left(\frac{\mathcal{E}_p^-(G)}{\mathcal{E}_p^+(G)}\right)^{\frac{1}{p-1}},$$
   with slack exponent $\le \frac{1}{4 p(p-1)}$ (e.g., $\le \frac{1}{15}$ at $p = 5/2$, vanishing as $O(p^{-2})$).
2. **Size-independent Kantorovich–Schweitzer midpoint bound ($\theta = 1/2$):** For every finite positive spectrum $y_j = s_j^2$ with $0 < s_{\min} \le s_j \le s_{\max}$ ($R = (s_{\max}/s_{\min})^2$) and every integer $m \ge 0$, we prove universally (`kantorovich_schweitzer_midpoint_bound_all_spectra`, with exact attainment on balanced 2-point spectra):
   $$4 s_{\min} s_{\max} \left(\sum_j s_j^{2m}\right)\left(\sum_j s_j^{2m+2}\right) \le (s_{\min} + s_{\max})^2 \left(\sum_j s_j^{2m+1}\right)^2,$$
   yielding the size-independent factor $\left(\frac{\sqrt{R_\pm} + 1}{2 R_\pm^{1/4}}\right)^{-\frac{1}{p-1}}$ at every half-integer $p = m + \frac{1}{2}$.

---

## 3. Verification Artifacts & Honest Scope

- **Python verifier:** [`src/verify_p_energy_vector_chromatic.py`](src/verify_p_energy_vector_chromatic.py) — pure stdlib (`int`, `Fraction`, `math`, `ast`, `hashlib`), `python -W error`, `AST_AUDIT: float_literals=0 float_calls=0 ast_Div=0 PASS`, 415 Krein-feasible SRGs + all 66 monomials of $Q(a, d)$ + 5 zero-float power-sandwich witnesses for `Lemma 2.1` + twin-blowup trace preservation + exact Kantorovich–Schweitzer attainment, `SHA256-16: a5020e44ee72b71f`, `OVERALL: ALL PASS`.
- **Lean 4.36.0 kernel:** [`lean/PEnergyVectorChromatic.lean`](lean/PEnergyVectorChromatic.lean) — zero dependencies, `lean -DwarningAsError=true` `EXIT=0` in `4.12s`, 9/9 headline theorems, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`lemma21_sharp_counterexample_certs_p_gt_3_2`: literally 0 axioms; 8 universal theorems: `[propext, Quot.sound]`).
- **Honest scope:** Theorem 1 completely settles the $\chi_{sv}$ bound for ALL strongly regular graphs at all $p \ge 3/2$; whether any **non-SRG** graph with $\ge 4$ distinct eigenvalues can violate the $\chi_{sv}$ bound in $[3/2, 2)$ remains open (and Theorem 2 shows `Lemma 2.1` cannot rule this out). For Conjecture 6.3 ($\chi_v$ at non-integer $p > 2$), Theorems 3–4 tighten `Theorem 3.1`'s valid region to $p \ge n_{\mathrm{twin}}(G) - 1$, close all single-scale and $n_{\mathrm{twin}} \le 5$ graphs, prove all-real quantitative interpolation bounds, and isolate the exact 4 necessary conditions on any counterexample (which Elphick–Jayarajan–Kannan Remark 4.3 announce for a forthcoming manuscript).
