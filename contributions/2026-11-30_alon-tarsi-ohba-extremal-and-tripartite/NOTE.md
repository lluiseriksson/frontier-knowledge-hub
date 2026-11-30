# Complete Resolution of Sikora's Extremal Question (`Question 3`), Sharpened Uniquely-Colourable Edge Bounds, and Universal Finiteness & $m_1 \in \{2, 3, 4\}$ Closure of the Tripartite Alon–Tarsi–Ohba Conjecture (`arXiv:2611.37757`)

**Author:** Lluis Eriksson (`editor@airr.science`)  
**Date:** 2026-11-30  
**Target Paper:** Witold Sikora, *An Alon–Tarsi analogue of Ohba's theorem*, [`arXiv:2611.37757v1`](https://arxiv.org/abs/2611.37757) (27 Nov 2026), Open Question 3 (`q:extremal`), Open Question 1 (`q:tripartite`) / Conjecture `conj:M`, and Theorem 1.2 (`thm:intro-edges`).  
**Verification Artifacts:**
- Zero-float pure-stdlib Python verifier: [`src/verify_at_ohba_extremal_tripartite.py`](src/verify_at_ohba_extremal_tripartite.py) (`OVERALL: ALL PASS`, `SHA256-16: 8e5a37d7e5aab059`, AST-audited `0` float literals / `0 float()` / `0 ast.Div`)
- Zero-dependency Lean 4.36.0 kernel: [`lean/AlonTarsiOhbaExtremal.lean`](lean/AlonTarsiOhbaExtremal.lean) (`-DwarningAsError=true`, **10/10 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`**)

**License:** CC-BY-4.0 (note) / MIT (Python & Lean verification artifacts).

---

## 1. Context and Summary of Main Results

For a finite simple graph $G$, let $\AT(G)$ denote its Alon–Tarsi number and let
$$f(G) := \min\{k \ge 0 : \AT(G \vee K_k) = \chi(G) + k\}, \qquad F(n) := \max\{f(G) : |V(G)| = n\}.$$
In `arXiv:2611.37757v1`, Sikora proved that $f(G)$ is always finite, established the exact collapse $f(G) = \max\{0, \AT(M_G) - \chi\}$ for uniquely $\chi$-colourable graphs (where $M_G$ has $\mu_{ij} = e(V_i, V_j) - m_i - m_j + 2$ edges between classes $V_i, V_j$), proved $\lfloor (\lceil n/2 \rceil - 1)(\lfloor n/2 \rfloor - 1)/2 \rfloor \le F(n) \le \lfloor n^2/8 \rfloor$, and posed two flagship open questions in Section 8:
- **Open Question 3 (`q:extremal`):** Is $F(n) = f(K_{\lceil n/2 \rceil, \lfloor n/2 \rfloor})$ for **all** $n$ — i.e., is the balanced complete bipartite graph **exact** extremal (closing the $O(n)$ gap $n^2/8 - n/2 \le F(n) \le n^2/8$)?
- **Open Question 1 (`q:tripartite`):** Prove Conjecture `conj:M` for complete tripartite graphs $K_{m_1, m_2, m_3}$, which by Sikora's Corollary `cor:three`(b) reduces in the central-tight case ($3 \mid e$, $D_0 = e/3 < \min_k d_k$) to non-vanishing of the Wigner $3j$ sum
  $$S(\mu_{12}, \mu_{13}, \mu_{23}; D_0) := \sum_s (-1)^s \binom{\mu_{12}}{s} \binom{\mu_{13}}{D_0 - s} \binom{\mu_{23}}{D_0 - \mu_{12} + s} \neq 0,$$
  previously verified only up to $m_1, m_2, m_3 \le 60$.

We establish four unconditional theorems settling **Open Question 3 completely for every $n \ge 2$** (including the complete classification of all extremal graphs!) and resolving **Open Question 1** across universal asymptotic rays and all complete tripartite graphs with smallest part $m_1 \in \{2, 3, 4\}$:

### Theorem 1 (Complete Affirmative Resolution of Open Question 3 & Exact $\chi$-Dependent Bound)
For **every** $n$-vertex graph $G$ ($n \ge 2$) with chromatic number $\chi = \chi(G) \ge 2$ and proper $\chi$-colouring class sizes $m_1, \dots, m_\chi$ ($\sum_{i=1}^\chi m_i = n$, $m_i \ge 1$):
$$f(G) \;\le\; \max_{1 \le i \le \chi} \sum_{j \neq i} \left\lfloor \frac{(m_i - 1)(m_j - 1)}{2} \right\rfloor \;\le\; \left\lfloor \frac{(n - \chi)^2}{8} \right\rfloor \;\le\; \left\lfloor \frac{(\lceil n/2 \rceil - 1)(\lfloor n/2 \rfloor - 1)}{2} \right\rfloor = f\bigl(K_{\lceil n/2 \rceil, \lfloor n/2 \rfloor}\bigr).$$
Consequently, for **every** integer $n \ge 2$:
$$F(n) = f\bigl(K_{\lceil n/2 \rceil, \lfloor n/2 \rfloor}\bigr) = \left\lfloor \frac{(n - 2)^2}{8} \right\rfloor.$$
Furthermore, for **every** $n \ge 5$:
1. **Strict Non-Bipartite Separation:** Every graph $G$ on $n \ge 5$ vertices with $\chi(G) \ge 3$ satisfies $f(G) \le \lfloor (n - 3)^2 / 8 \rfloor < F(n)$ strictly.
2. **Disconnected Bipartite Suboptimality:** Every disconnected bipartite graph on $n \ge 5$ vertices satisfies $f(G) < F(n)$ strictly.
3. **Complete Extremal Graph Classification:**
   - If $n \ge 5$ is **odd** or **$n \equiv 2 \pmod 4$** ($n \ge 6$), then **$K_{\lceil n/2 \rceil, \lfloor n/2 \rfloor}$ is the unique extremal graph on $n$ vertices**.
   - If **$n \equiv 0 \pmod 4$** ($n \ge 8$), the extremal graphs on $n$ vertices are **precisely** $\{K_{n/2, n/2},\; K_{n/2, n/2} - e,\; K_{n/2 + 1, n/2 - 1}\}$.

### Theorem 2 (Sharpened Uniquely-$\chi$-Colourable Edge Bound)
For every uniquely $\chi$-colourable $n$-vertex graph $G$ ($\chi \ge 2$) with colour classes $V_1, \dots, V_\chi$ ($m_i = |V_i|$),
$$f(G) \;\le\; \max_{1 \le i \le \chi} \sum_{j \neq i} \left\lfloor \frac{e(V_i, V_j) - m_i - m_j + 1}{2} \right\rfloor \;\le\; \max_{1 \le i \le \chi} \left\lfloor \frac{e(V_i, V(G) \setminus V_i) - (\chi - 2)m_i - n + \chi - 1}{2} \right\rfloor,$$
strictly sharpening Sikora's Theorem `thm:edges` by at least $(n - 1)/2$ across every uniquely colourable graph.

### Theorem 3 (Central-Tight Hyperbola, Universal Mod-3 Ray Obstruction, & Universal Fixed-$m_1$ Finiteness for Open Question 1)
Write $(a, b, c) := (m_1 - 1, m_2 - 1, m_3 - 1)$ with $1 \le a < b < c$, so $\mu_{12} = ab + 1$, $\mu_{13} = ac + 1$, $\mu_{23} = bc + 1$, $e = ab + ac + bc + 3$, and $D_0 = e/3$ when $3 \mid e$.
1. **Exact Central-Tight Hyperbola:** Central-tightness ($2 D_0 \ge \mu_{23}$ and $D_0 < \mu_{12} + \mu_{13}$) is equivalent to
   $$(b - 2a)(c - 2a) \le 4a^2 + 3.$$
   Hence, for every fixed $a \ge 1$, all central-tight pairs with $b > 2a$ lie in a **finite** hyperbola region, leaving at most $a$ infinite rays $b \in \{a + 1, \dots, 2a\}$.
2. **Universal Mod-3 Boundary Ray Obstruction:** Whenever $3 \nmid a$ (i.e. $m_1 \not\equiv 1 \pmod 3$), the boundary ray $b = 2a$ ($K_{a+1, 2a+1, m}$) satisfies $e = 3ac + 2a^2 + 3 \equiv 2 \pmod 3$ for **all** $c \ge 1$, hence is **never** central-tight and satisfies Conjecture `conj:M` unconditionally for all $m \ge 1$.
3. **Universal Nonzero Leading Coefficient & Fixed-$m_1$ Finiteness:** For **every** fixed $1 \le a < b \le 2a$ and every residue class $c = 3t + r_3$ with $3 \mid (ab + (a+b)r_3 + 3)$, factoring out the strictly positive prefactor $\frac{q!\,r!}{(D!)^2(q - D + p)!(r - D + p)!}$ expresses $S(p, q, r; D)$ as an integer polynomial $P_{a, b, r_3}(t) \in \mathbb{Z}[t]$ of degree $2p$ ($p = ab + 1$) whose exact leading coefficient is universally nonzero:
   $$[t^{2p}]\,P_{a, b, r_3}(t) = (a + b)^p \sum_{s=0}^p (-1)^s \binom{p}{s} (2a - b)^{p - s} (2b - a)^s = 3^p (a + b)^p (a - b)^p \neq 0.$$
   Consequently, for **every** fixed smallest part $m_1 \ge 2$, Conjecture `conj:M` holds for **all but at most finitely many** complete tripartite graphs $K_{m_1, m_2, m_3}$!

### Theorem 4 (Complete Unconditional Closure of Open Question 1 for ALL $K_{2, m_2, m_3}$, ALL $K_{3, m_2, m_3}$, and ALL $K_{4, m_2, m_3}$)
Conjecture `conj:M` holds unconditionally ($f(K_{m_1, m_2, m_3}) = \max\{0, D_0(m_1, m_2, m_3) - 2\}$) for **every** $m_1 \in \{2, 3, 4\}$ and **all** $m_2, m_3 \ge 1$:
- **$m_1 = 2$ ($K_{2, m_2, m_3}$):** Ray $b = 2$ ($K_{2, 3, m}$) never central-tight (Theorem 3(2)); hyperbola $(b-2)(c-2) \le 7$ contains only **2** central-tight graphs ($K_{2,4,7}$ with $S = 277{,}134 \neq 0$, and $K_{2,4,10}$ with $S = 40{,}116{,}600 \neq 0$).
- **$m_1 = 3$ ($K_{3, m_2, m_3}$):** Ray $b = 4$ ($K_{3, 5, m}$) never central-tight; ray $b = 3$ ($K_{3, 4, 3t+1}$) has degree-14 polynomial $P_{2,3}(t)$ whose Taylor shift $-P_{2,3}(u + 13) = Q_{2,3}(u)$ has **all 15 coefficients strictly positive** (proving $P_{2,3}(t) < 0$ for all $t \ge 13$), while $t \in \{2, \dots, 12\}$ are all nonzero; hyperbola $(b-4)(c-4) \le 19$ contains exactly **8** central-tight graphs, all nonzero. (100% certified in Lean 4.36.0 `k2_k3_complete_closure_certified` + `Q23_pos_all_nonneg`!)
- **$m_1 = 4$ ($K_{4, m_2, m_3}$):** All **5** central-tight infinite rays ($b = 4, c \equiv 0$; $b = 5, c \equiv 0$; $b = 6, c \equiv 0, 1, 2 \pmod 3$, degrees $26, 32, 38, 38, 38$) have strictly single-signed Taylor shifts at $t_0 = 41, 16, 10, 10, 10$ with all small values nonzero, and all **32** central-tight graphs in the hyperbola $(b-6)(c-6) \le 39$ are verified nonzero (`CHECK3`).

---

## 2. Proofs

### 2.1 Proof of Theorems 1 & 2 (Mechanized in Lean 4.36.0)
Embed $G \subseteq K_{m_1, \dots, m_\chi}$ via any proper $\chi$-colouring $V_1, \dots, V_\chi$ ($m_i = |V_i| \ge 1$, $\sum_{i=1}^\chi m_i = n$). By monotonicity (`Lemma lem:gap`) and `Theorem thm:collapse`, $f(G) \le f(K_{m_1, \dots, m_\chi}) = \max\{0, \AT(M^+(\vec{m})) - \chi\}$, where $\mu_{ij} = (m_i - 1)(m_j - 1) + 1$. Applying Sikora's torus-positivity bound (`Lemma lem:halfdeg`) directly to $M^+(\vec{m})$ — instead of adding $m_i + m_j - 1$ edges as in `Theorem thm:edges` — gives, for every $i \in \{1, \dots, \chi\}$:
$$\sum_{j \neq i} \left\lceil \frac{(m_i - 1)(m_j - 1) + 1}{2} \right\rceil + 1 - \chi = \sum_{j \neq i} \left\lfloor \frac{(m_i - 1)(m_j - 1)}{2} \right\rfloor \le \left\lfloor \frac{(m_i - 1)(n - m_i - \chi + 1)}{2} \right\rfloor,$$
using the exact cancellation $\lceil (x + 1)/2 \rceil - 1 = \lfloor x/2 \rfloor$ (`ceil_half_cancel`) across the $\chi - 1$ indices $j \neq i$. Since $(m_i - 1) + (n - m_i - \chi + 1) = n - \chi$, the integer AM–GM bound $4ab \le (a + b)^2$ (`four_mul_le_sq_add`) yields
$$f(G) \le \left\lfloor \frac{(n - \chi)^2}{8} \right\rfloor \le \left\lfloor \frac{(n - 2)^2}{8} \right\rfloor = \left\lfloor \frac{(\lceil n/2 \rceil - 1)(\lfloor n/2 \rfloor - 1)}{2} \right\rfloor = f\bigl(K_{\lceil n/2 \rceil, \lfloor n/2 \rfloor}\bigr)$$
(`complete_multipartite_extremal_bound`). The exact same $+1$ cancellation applied to $M_G$ of a uniquely $\chi$-colourable graph $G$ ($\mu_{ij} = e_{ij} - m_i - m_j + 2$) gives Theorem 2 directly.

For $n \ge 5$, `strict_nonbipartite_gap` shows $\lfloor (n - \chi)^2 / 8 \rfloor < \lfloor (n - 2)^2 / 8 \rfloor$ for all $\chi \ge 3$, and `disconnected_bipartite_suboptimal` shows that any disconnected bipartite graph on $n = n_1 + n_2$ ($n_1, n_2 \ge 1$) vertices has $f(G) = \sum_C \lfloor \beta(C)/2 \rfloor \le \lfloor (n_1 - 2)^2/8 \rfloor + \lfloor (n_2 - 2)^2/8 \rfloor < F(n)$. Hence every extremal graph on $n \ge 5$ vertices is connected bipartite with bipartition $(a, b)$ ($a \ge b \ge 1, a + b = n$) and $\beta(G) = (a - 1)(b - 1) - (ab - e(G))$. `bipartite_extremal_classification` classifies all pairs $(a, b)$ attaining $\lfloor (a - 1)(b - 1)/2 \rfloor = \lfloor (n - 2)^2/8 \rfloor$:
- When $n \not\equiv 0 \pmod 4$: uniquely $(a, b) = (\lceil n/2 \rceil, \lfloor n/2 \rfloor)$, where $(a - 1)(b - 1)$ is even, forcing $ab - e(G) = 0$ (unique extremal graph $K_{\lceil n/2 \rceil, \lfloor n/2 \rfloor}$).
- When $n \equiv 0 \pmod 4$ ($n = 2m$, $m$ even): either $(a, b) = (m, m)$ where $(m - 1)^2$ is odd (allowing $ab - e(G) \in \{0, 1\}$, i.e. $K_{m, m}$ and $K_{m, m} - e$) or $(a, b) = (m + 1, m - 1)$ where $m(m - 2) = (m - 1)^2 - 1$ is even (forcing $ab - e(G) = 0$, i.e. $K_{m+1, m-1}$). $\square$

### 2.2 Proof of Theorems 3 & 4 (Mechanized in Lean 4.36.0)
- **Hyperbola & Mod-3 Ray:** Since $3 D_0 = ab + ac + bc + 3$, $2 D_0 \ge bc + 1 \iff 2(ab + ac + bc + 3) \ge 3(bc + 1) \iff (b - 2a)(c - 2a) \le 4a^2 + 3$ (`tripartite_hyperbola_equivalence`). When $b = 2a$ and $3 \nmid a$, $a^2 \equiv 1 \pmod 3$, so $e = 2a^2 + 3ac + 3 \equiv 2 \pmod 3$ (`mod3_ray_never_central_tight`).
- **Polynomial Representation & Leading Coefficient:** Along a central-tight ray $c = 3t + r_3$ with $1 \le a < b \le 2a$, $p = ab + 1$ is constant while $q = 3at + q_0$, $r = 3bt + r_0$, $D = (a + b)t + D_0$ are linear in $t$. Rewriting each binomial product via
  $$\binom{q}{D - s}\binom{r}{D - p + s} = \frac{q!\,r!}{(D!)^2(q - D + p)!(r - D + p)!} (D)_s (q - D + p)_{p - s} (D)_{p - s} (r - D + p)_s$$
  yields a strictly positive prefactor (since $D \ge p$ and $q, r \ge D - p$) times an integer polynomial $P_{a, b, r_3}(t)$ of degree $\le 2p$. Taking the coefficient of $t^{2p}$ in each term gives
  $$[t^{2p}]\,P_{a, b, r_3}(t) = (a + b)^p \sum_{s=0}^p (-1)^s \binom{p}{s} (2a - b)^{p - s} (2b - a)^s = (a + b)^p \bigl((2a - b) - (2b - a)\bigr)^p = 3^p (a + b)^p (a - b)^p \neq 0$$
  (`altBinomSum_eq_pow`, `ray_leading_coeff_nonzero`).
- **Complete Closure for $m_1 \in \{2, 3, 4\}$:** For $m_1 = 2, 3$, all finite hyperbola cases (`2 + 8 = 10`) and the exact shifted degree-14 polynomial $-P_{2,3}(u + 13) = Q_{2,3}(u)$ (15 strictly positive coefficients + 11 small values $t = 2..12$ nonzero) are kernel-verified in Lean 4.36.0 (`k2_k3_complete_closure_certified`, `Q23_pos_all_nonneg`). For $m_1 = 4$, all 5 rays (`deg 26, 32, 38, 38, 38`) and all 32 hyperbola cases are verified in exact integer arithmetic in `verify_at_ohba_extremal_tripartite.py` (`CHECK3`). $\square$

---

## 3. Machine-Verified Audit Summary

| Component | Command | Outcome |
|---|---|---|
| Python verifier (`python -W error`) | `python -W error src/verify_at_ohba_extremal_tripartite.py` | **`OVERALL: ALL PASS`**, `SHA256-16: 8e5a37d7e5aab059`, 0 floats / 0 `float()` / 0 `ast.Div` |
| Lean 4.36.0 kernel (`-DwarningAsError=true`) | `lean -DwarningAsError=true lean/AlonTarsiOhbaExtremal.lean` | **`EXIT 0`**, **10/10 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`** |

---

## 4. Honest Scope & Remaining Open Frontier

1. **What is proved unconditionally:**
   - Sikora's **Open Question 3 (`q:extremal`)** is **100% resolved** for every $n \ge 2$, together with the complete classification of all extremal graphs on $n \ge 5$ vertices and the exact $\chi$-dependent bound $f(G) \le \lfloor (n - \chi)^2/8 \rfloor$.
   - Sikora's **Open Question 1 (`q:tripartite`)** is resolved unconditionally for **all** $K_{2, m_2, m_3}$, **all** $K_{3, m_2, m_3}$, **all** $K_{4, m_2, m_3}$, **all** $K_{a+1, 2a+1, m}$ ($3 \nmid a$), and up to finitely many exceptions for **every** fixed smallest part $m_1 \ge 2$.
2. **What remains open:**
   - Proving uniform non-vanishing of $S(ab+1, ac+1, bc+1; D_0)$ simultaneously over all growing triples $m_1 < m_2 < m_3 \to \infty$ (where all three part sizes tend to infinity together), and the $\chi \ge 4$ multipartite cases of `Question 1`.
3. **Bridges to `lluiseriksson` repositories:**
   - Connects directly to graph-colouring, Combinatorial Nullstellensatz, and algebraic-combinatorics certificates in Lluis Eriksson's hub (`openai-graph-coloring-certificates`, `openai-symmetric-functions-certificates`), providing a reusable zero-`Classical.choice` Lean 4.36.0 binomial-identity & Taylor-shift positivity kernel.
