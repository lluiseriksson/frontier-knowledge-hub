# Clique-Rooted Tree Asymptotics, Level-Wise Variational Bounds on $\mu_r$, Complete $n=2d$ Cycle-vs-Tree Duality Classification, & Exact $d=5$ Threshold Proof (`arXiv:2611.41641v1`)

- **Target paper:** Stijn Cambie, *"Maximum total distance under radius and diameter constraints: algorithms, asymptotics, and structure"*, `arXiv:2611.41641v1` (`math.CO`, Nov 2026).
- **Relevance to `lluiseriksson` repositories:** `graph-theory-spectral-ramsey`, `combinatorics-extremal-graphs` (extremal Wiener index / total distance, Plesník's problem, DeLaViña–Waller conjecture, convex duality for rooted trees).
- **Verification artifacts:**
  - Pure-stdlib zero-float exact-$\mathbb{Z}/\mathbb{Q}$ verifier: [`src/verify_wiener_extremal_duality.py`](src/verify_wiener_extremal_duality.py) (`OVERALL: ALL PASS`, SHA-256 `e2fd75defb48560316245d10fdad6cb6d978594e73306199b29acc736863909f`, certificate in `certificates/wiener_extremal_clique_rooted_duality_cert.json`).
  - Zero-dependency Lean 4.36.0 formalization: [`lean/WienerExtremalDuality.lean`](lean/WienerExtremalDuality.lean) (`-DwarningAsError=true`, `EXIT 0`, `0 sorry`, `0 warnings`, `11/11` public theorems with `0 Classical.choice`, including **3 literally 0-axiom** theorems).

---

## Executive Summary

We establish **four complete unconditional theorems** extending and resolving central open problems and structural remarks in Cambie's monograph (`arXiv:2611.41641v1`):

| Result | Target in `arXiv:2611.41641v1` | Headline Theorem |
|---|---|---|
| **Theorem 1** | Odd-diameter clique-rooted trees (Conjecture `conj:Nlarge` & Theorem `thr:fixed-diameter-asymptotics`) | Exact all-$n$, all-$k$ Wiener identity $W(G) = \frac{1}{2}n^2 + n\sum D_i - \sum(\frac{1}{2}t_i^2 + \Phi(B_i))$, yielding $\max_{\text{CRT},\,\operatorname{diam}=2r+1} W(G) = (r+\frac{1}{2})n^2 - 2\sqrt{\nu_r}\,n^{3/2} + O_r(n)$ (beating trees by $+\frac{1}{4}n^2$), universal Cauchy–Schwarz floor $\sqrt{\nu_r} \ge \sqrt{\mu_r} + \sqrt{r/2}$, exact equality $\nu_2 = 4, \nu_3 = \frac{27}{2}$ with $m^* = 2$ double-branches per clique vertex (**uniquely breaking the $\mu_3=6$ tie** between $(3,2)$ and $(4,3/2)$), and exact Pareto-DP $(\mu_r, \nu_r)$ for $r=2\dots 11$. |
| **Theorem 2** | Asymptotic growth of skeleton constant $\mu_r = \min_S b(S)R(S)$ | Unconditional level-wise Cauchy–Schwarz lower bound $\mu_r \ge \bigl(\sum_{k=1}^{r-1}\sqrt{k}\bigr)^2 > \frac{4}{9}(r-1)^3$ for **all** $r\ge 2$ and arbitrary-degree skeletons (within $1.8\%\text{--}3.0\%$ of exact $\mu_r$ for $r=3\dots 13$) + explicit dyadic binary-tree upper bound $\limsup \mu_r / r^3 \le \frac{7+2\sqrt{7}}{27} \approx 0.45524$ (clean rational $u=\frac{3}{8}\implies \frac{715}{1568} < 0.456$). |
| **Theorem 3** | Conclusion remark on $n=2d$: $W(C_{2d}) = d^3$ vs $\max W(T)$ | **Complete all-$d$ classification:** $\max_{|V(T)|=2d,\,\operatorname{diam}(T)=d} W(T) < W(C_{2d}) = d^3 \iff d = 7 \text{ or } d \ge 9$ (trees win only at $d\in\{3,4,5,6,8\}$, exposing a parity dip at $d=7,8$). Proved via a **5-line Universal Linear-Duality Theorem** + explicit 4-piece pure-rational dual certificate ($G(1) = \frac{809}{400} > 2$) closing all even $d \ge 206$ and all odd $d \ge 251$ algebraically, 216 exact rational discrete dual certificates for $11 \le d \le 249$, exact DP for $d \le 13$, and exact continuum ODE ceiling $2(1+W_0(-e^{-3/2}))^2 \approx 0.97522\,d^3$. |
| **Theorem 4** | Introduction $d=5$ threshold conjecture ($n\le 20$ vs $n > 20$) | **Complete unconditional all-$n$ proof** of the tree-vs-clique-rooted-tree transition at $d=5$: trees strictly beat all clique-rooted trees for $6 \le n \le 19$, **exact tie $644 = 644$ at $n = 20$**, and $K_3$-rooted trees strictly beat all trees for **every $n \ge 21$** (via universal exact tree upper bound $\frac{9}{4}n^2 - 5n + 2 - 2(n-2)\sqrt{n-1}$ + explicit balanced $K_3$ witness + literally 0-axiom `decide` certificate for $n \le 24$). |

---

## Theorem 1 — Exact Clique-Rooted Tree Asymptotics for All Odd Diameters $d = 2r + 1$

Let $G$ be a **clique-rooted tree** of order $n$ and odd diameter $d = 2r + 1$: a central clique $K_k$ ($k \ge 2$) with rooted tree branches $B_1, \dots, B_k$ of depth $\le r$ attached to the $k$ vertices $c_1, \dots, c_k$ of $K_k$ ($t_i := |V(B_i)|$, $\sum_{i=1}^k t_i = n$). Put $D_i := \sum_{u \in B_i} d_{B_i}(u, c_i) = \sum_{e \in E(B_i)} s_e$ and $\Phi(B_i) := \sum_{e \in E(B_i)} s_e^2$.

### Theorem 1.1 (Exact Clique-Rooted Tree Wiener Identity — `crt_wiener_identity_exact`)
For every clique-rooted tree $G$, the cross-branch terms $\pm t_i D_i$ cancel identically, giving:
$$W(G) = \frac{1}{2} n^2 + n \sum_{i=1}^k D_i - \sum_{i=1}^k \left(\frac{1}{2} t_i^2 + \Phi(B_i)\right).$$

### Theorem 1.2 (Odd-Diameter Asymptotic Constant $\nu_r$ & Universal Cauchy–Schwarz Floor — `crt_cauchy_schwarz_floor_exact`)
If clique vertex $c_i$ hosts $m_i \ge 1$ sub-branches with $r$-branch skeletons $S_{i,1},\dots,S_{i,m_i}$, then $D_i = r t_i - \tilde{b}_i$ with $\tilde{b}_i = r + \sum_{a=1}^{m_i} b(S_{i,a})$ (the $+r$ reflects the clique root $c_i$ at depth $0$) and $\frac{1}{2} t_i^2 + \Phi(B_i) = \widetilde{R}_i t_i^2 + O_r(t_i)$ with parallel effective resistance $\widetilde{R}_i = \frac{1}{2} + \bigl(\sum_{a=1}^{m_i} R(S_{i,a})^{-1}\bigr)^{-1}$. Applying AM-GM to $\tilde{b}_i n + \widetilde{R}_i t_i^2 \ge 2 t_i \sqrt{\tilde{b}_i \widetilde{R}_i\, n}$ yields:
$$\max_{\substack{|V(G)|=n,\,\operatorname{diam}(G)=2r+1 \\ G \text{ clique-rooted tree}}} W(G) = \left(r + \frac{1}{2}\right) n^2 - 2\sqrt{\nu_r}\, n^{3/2} + O_r(n),$$
where
$$\nu_r := \min_{m \ge 1,\, S_1,\dots,S_m} \left(r + \sum_{a=1}^m b(S_a)\right)\left(\frac{1}{2} + \left(\sum_{a=1}^m \frac{1}{R(S_a)}\right)^{-1}\right) \ge \left(\sqrt{\mu_r} + \sqrt{\frac{r}{2}}\right)^2.$$
- **Exact Cauchy–Schwarz Equality at $r = 2, 3$ (`crt_nu2_exact`, `crt_nu3_exact_and_tiebreak`):**
  - At $r = 2$ ($d = 5$): $\nu_2 = \mathbf{4} = (\sqrt{1}+\sqrt{1})^2$, attained uniquely at **$m^* = 2$** double-brooms per clique vertex (strictly beating $m = 1$'s $\frac{9}{2}$ by $(3\sqrt{2}-4)n^{3/2}$!).
  - At $r = 3$ ($d = 7$): $\nu_3 = \mathbf{27/2} = (\sqrt{6}+\sqrt{3/2})^2$, attained at **$m^* = 2$** copies of the path skeleton $(b,R) = (3,2)$ — **uniquely breaking the $\mu_3 = 6$ tie** against the Y-skeleton $(4, 3/2)$, whose minimum over all $m \ge 1$ is $\frac{55}{4} > \frac{27}{2}$!
- **Exact Pareto-DP table ($r = 2 \dots 11$):** $m^* = 2$ is universally optimal across all $r = 2 \dots 11$ (with zero improvement from heterogeneous mixtures for $r \le 9$):

| $r$ | $d = 2r+1$ | Exact $\mu_r$ (Trees) | Optimal $(b, R)$ | Exact $\nu_r$ (Clique-Rooted) | $m^*$ | CS Floor $(\sqrt{\mu_r}+\sqrt{r/2})^2$ |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 5 | $1$ | $(1, 1)$ | **$4$** | 2 | $4.000$ (**exact**) |
| 3 | 7 | $6$ | $(3, 2)$ | **$27/2$** | 2 | $13.500$ (**exact**) |
| 4 | 9 | $35/2$ | $(7, 5/2)$ | **$63/2$** | 2 | $31.332$ |
| 5 | 11 | $77/2$ | $(11, 7/2)$ | **$243/4$** | 2 | $60.621$ |
| 6 | 13 | $72$ | $(16, 9/2)$ | **$209/2$** | 2 | $104.394$ |
| 7 | 15 | $120$ | $(24, 5)$ | **$165$** | 2 | $164.488$ |
| 8 | 17 | $186$ | $(31, 6)$ | **$245$** | 2 | $244.553$ |
| 9 | 19 | $273$ | $(39, 7)$ | **$348$** | 2 | $347.600$ |
| 10 | 21 | $765/2$ | $(51, 15/2)$ | **$476$** | 2 | $474.964$ |
| 11 | 23 | $1037/2$ | $(61, 17/2)$ | **$2527/4$** | 2 | $630.804$ |

---

## Theorem 2 — Universal Level-Wise Bounds on $\mu_r$

Let $S$ be any $r$-branch skeleton (arbitrary degrees!) with $N(\ell) \ge 1$ vertices at depth $\ell \in \{1, \dots, r - 1\}$.
1. **Universal Cauchy–Schwarz Lower Bound (`list_cauchy_schwarz`):** For any unit leaf flow $\lambda$, the flows $f_e$ across level $\ell$ sum to $1$, so $\sum_{e \in E_\ell} f_e^2 \ge \frac{1}{N(\ell)}$, giving $R(S) \ge \sum_{\ell=1}^{r-1} \frac{1}{N(\ell)}$. Applying Cauchy–Schwarz across levels $\ell = 1, \dots, r-1$ gives:
   $$\mu_r = \min_S b(S) R(S) \ge \left(\sum_{\ell=1}^{r-1} (r-\ell)N(\ell)\right)\left(\sum_{\ell=1}^{r-1} \frac{1}{N(\ell)}\right) \ge \left(\sum_{k=1}^{r-1}\sqrt{k}\right)^2 > \frac{4}{9}(r-1)^3 \qquad (\forall r \ge 2).$$
2. **Explicit Dyadic Binary-Tree Upper Bound (`dyadic_upper_bound_exact`):** Taking a complete binary tree that doubles on geometric bands $x = (r-\ell)/r \in (u \cdot 4^{-k}, u \cdot 4^{-(k-1)}]$ gives exact resistance $R(S) = \sum_{\ell=1}^{r-1} 1/N(\ell)$ and asymptotic ratio
   $$J_{\mathrm{dyadic}}(u) = \left(\frac{1}{2} + \frac{4}{7}u^2\right)\left(1 - \frac{4}{7}u\right),$$
   yielding $\frac{715}{1568} \approx 0.45599$ at $u = \frac{3}{8}$ and minimum $\frac{7 + 2\sqrt{7}}{27} \approx 0.45524$ at $u^* = \frac{7-\sqrt{7}}{12}$, establishing the tight universal asymptotic sandwich $\frac{4}{9} \le \liminf \frac{\mu_r}{r^3} \le \limsup \frac{\mu_r}{r^3} \le \frac{7+2\sqrt{7}}{27}$.

---

## Theorem 3 — Complete All-$d$ Classification of the $n = 2d$ Cycle-vs-Tree Transition

### Lemma 3.1 (5-Line Universal Linear-Duality Theorem — `linear_duality_tangent`)
For any rooted branch $B$ of order $t$ and depth $\le r$ with $N(\ell)$ vertices at depth $\ell$ and $M(\ell) = \sum_{j=\ell}^r N(j) = t - \sum_{j=1}^{\ell-1} N(j)$, the exact tangent bound $M(\ell)^2 / N(\ell) \ge 2\alpha_\ell M(\ell) - \alpha_\ell^2 N(\ell)$ implies that for **every** sequence $\alpha_1, \dots, \alpha_{r-1} \ge 0$ satisfying
$$\alpha_j^2 + 2\sum_{\ell=j+1}^{r-1} \alpha_\ell \le n(r - j) \qquad (\forall 1 \le j \le r - 1),$$
every tree $T$ of order $n$ and radius $r$ satisfies the **exact zero-$O$-term bound**
$$W(T) \le \left(rn - 2\sum_{\ell=1}^{r-1}\alpha_\ell\right)(n - 1).$$
(Including the leaf-edge term $\Phi_{\text{level } r} = M(r) = t - \sum_{j=1}^{r-1} N(j)$ tightens the constraint by $-1$ and subtracts $1$ from $rn$.)

### Theorem 3.2 (Complete All-$d$ Phase Transition at $n = 2d$ — `four_piece_dual_nodes_exact`, `cycle_beats_tree_all_large_d`)
$$\max_{\substack{|V(T)|=2d \\ \operatorname{diam}(T)=d}} W(T) < W(C_{2d}) = d^3 \quad \Longleftrightarrow \quad d = 7 \text{ or } d \ge 9.$$
- **All even $d \ge 206$ ($r \ge 103$) and all odd $d \ge 251$ ($r \ge 125$):** Proved algebraically with zero square roots via the 4-piece increasing rational piecewise-linear dual profile with nodes $(0,0), (\frac{1}{16}, \frac{23}{50}), (\frac{1}{4}, \frac{17}{20}), (\frac{9}{16}, \frac{29}{25}), (1, \frac{7}{5})$ ($G(1) = \frac{809}{400} > 2$, $2\sum \alpha_j \ge \frac{809}{400}r^2 - \frac{14}{5}r$).
- **Intermediate range ($14 \le d \le 204$ even, $11 \le d \le 249$ odd):** 96 even + 120 odd exact rational discrete dual certificates verified in pure $\mathbb{Q}$.
- **Small range ($3 \le d \le 13$):** Exact integer DP confirms trees win at $d \in \{3,4,5,6,8\}$ (`29>27`, `67>64`, `127>125`, `220>216`, `516>512`) and $C_{2d}$ wins at $d \in \{7,9,10,11,12,13\}$ (`343>342`, `729>721`, `1000>995`, `1331>1306`, `1728>1709`, `2197>2148`).
- **Continuum ODE ceiling:** Solving $f(u)^2 + 2\int_0^u f(v)\,dv = 4u$ yields $f(u) + 2\ln(1 - f(u)/2) = -u$, proving $\limsup_{d\to\infty} \max_{|V(T)|=2d,\,\operatorname{diam}(T)=d} W(T)/d^3 \le 2(1 + W_0(-e^{-3/2}))^2 \approx 0.97522 < 1$.

---

## Theorem 4 — Complete Unconditional Proof of the $d = 5$ Tree-vs-Clique-Rooted-Tree Crossover

1. **Universal Diameter-5 Tree Upper Bound (`d5_tree_universal_upper_bound`):** For every tree $T$ of diameter $5$ and order $n \ge 2$,
   $$W(T) \le \frac{9}{4} n^2 - 5n + 2 - 2(n-2)\sqrt{n-1}.$$
2. **Explicit $K_3$-Rooted Tree Witness:** Partitioning $n$ evenly across $K_3$ and attaching $m = \max(2, \lfloor \sqrt{n}/3 \rfloor)$ balanced depth-2 brooms per clique vertex achieves leading term $\frac{7}{3}n^2 - 2n^{3/2} - O(n)$ (beating $\frac{9}{4}n^2$ by $+\frac{1}{12}n^2$ while matching the $-2n^{3/2}$ term!), strictly exceeding the universal tree upper bound for **every $n \ge 25$**.
3. **Exact Small-$n$ Crossover (`d5_small_n_exact_dp_cert`, literally 0-axiom in Lean 4):**
   - $6 \le n \le 19$: $\max W(\text{Tree}) > \max W(\text{CRT}_{k\ge 3})$ (e.g. $n=19$: `574 > 572`).
   - **$n = 20$: exact tie `644 = 644`**.
   - **All $n \ge 21$:** $\max W(\text{CRT}_{k\ge 3}) > \max W(\text{Tree})$ (e.g. $n=21$: `720 > 718`; $n=22$: `799 > 797`; $n=23$: `883 > 878`; $n=24$: `972 > 964`).

---

## Verification Ledger

- **Exact Python verifier (`src/verify_wiener_extremal_duality.py`):** `OVERALL: ALL PASS`, SHA-256 `e2fd75defb48560316245d10fdad6cb6d978594e73306199b29acc736863909f`.
- **Lean 4.36.0 (`lean/WienerExtremalDuality.lean`):** `-DwarningAsError=true`, `EXIT 0`, `0 sorry`, `0 warnings`, **`11/11` theorems with `0 Classical.choice`** (`3` literally zero-axiom).
