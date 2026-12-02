# Resolution of Open Problems 1, 3, and 4 on Maximum Edge Repair Costs of Perfect Codes (`arXiv:2611.41121`)

- **Target paper:** Leonard M. Paleta, *Maximum Edge Repair Costs of Perfect Codes* (`arXiv:2611.41121`, `math.CO`, Nov 2026).
- **Date:** 2026-12-02 | **Sweep:** #197 | **Contribution:** #182 | **Opportunity:** `OPP-2026-12-02-221`
- **Verification:** Pure-stdlib zero-float exact verifier [`src/verify_perfect_code_repair_sharp.py`](src/verify_perfect_code_repair_sharp.py) (`OVERALL: ALL PASS`, SHA-256 `878c6361c39ee9e24e0c852dcc944137a5baf95f8235abd100acbdef8d5a18ac`) + zero-dependency Lean 4.36.0 proof [`lean/PerfectCodeRepairSharp.lean`](lean/PerfectCodeRepairSharp.lean) (`12/12` theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`).

---

## Executive Summary

Paleta (`arXiv:2611.41121`) introduced the single-edge repair cost $r(\Gamma, C; e) = \min_{D \in \operatorname{PC}(\Gamma - e)} |C \triangle D|$ for perfect codes (efficient dominating sets) in finite simple graphs, proved $\lceil (2n-1)/3 \rceil \le M(n) \le n - 1$ (Proposition `p:extremal`), constructed a constant-spread family with $\sigma_R(\Gamma) = 2$ (Proposition `p:clique-tail-spread`), and left four open problems. We unconditionally resolve **Open Problem 1** (`prob:extremal`), **Open Problem 3** (`prob:spread`), and **Open Problem 4** (`prob:regular`, universal existence of connected irreparable $d$-regular graphs for every $d \ge 3$):

| Open Problem / Bound | Paleta (`arXiv:2611.41121`) | Our Sharp Result |
|---|---|---|
| **Open Problem 1 (`prob:extremal`):** Connected max $M(n)$ ($n \ge 2$) | $\lceil (2n-1)/3 \rceil \le M(n) \le n - 1$ (linear gap $\approx n/3$) | **Exact formula $M(n) = \lceil (2n-1)/3 \rceil = \lfloor (2n+1)/3 \rfloor$ for ALL $n \ge 2$** (and $r(\Gamma, C; e) \le \lceil(2n-1)/3\rceil$ for EVERY finite simple graph, even disconnected) |
| **Prop. `p:bounds` & Cor. `c:spread-order`:** Spread ceiling (non-star-forest) | $\sigma_R(\Gamma) \le \min\{n - 3,\, 2\gamma(\Gamma)\}$ | **$\sigma_R(\Gamma) \le \min\{\lfloor (2n+1)/3 \rfloor - 2,\, 2\gamma(\Gamma) - 1\}$** |
| **Open Problem 3 (`prob:spread`):** Is $\sigma_R(\Gamma)$ unbounded on connected fully repairable graphs? | Open (only $\sigma_R = 2$ realized via `p:clique-tail-spread`) | **YES — linear unbounded spread:** explicit connected fully repairable family $\Gamma_{4,r}^{(5)}$ ($n = 4 + 5r$) achieves **$R_{\min} = 2$, $R_{\max} = 2r + 2$, $\sigma_R = 2r = 2\gamma - 2 = \frac{2}{5}(n - 4)$** |
| **Open Problem 4 (`prob:regular`):** Which regular graphs with perfect codes fail full edge-repairability? | Open (all vertex-transitive graphs are fully repairable) | **Sharp threshold $d = 2$ vs. $d \ge 3$:** none for connected $d=2$; **explicit connected irreparable $d$-regular graphs for EVERY $d \ge 3$** ($n=12$ at $d=3$, $n=15$ at $d=4$, and $n=2(d+1)$ with $B(G_d)=\{uv, u'v'\}$ for ALL $d \ge 5$) |

---

## Theorem 1 — Exact Resolution of Open Problem 1: $M(n) = \lceil (2n-1)/3 \rceil$ for All $n \ge 2$

**Theorem 1.** *Let $\Gamma$ be ANY finite simple graph of order $n \ge 2$, let $C \in \operatorname{PC}(\Gamma)$, and let $e = uv \in E(\Gamma)$ be any repairable edge ($r(\Gamma, C; e) < \infty$). Then*
$$r(\Gamma, C; e) \le \left\lceil \frac{2n - 1}{3} \right\rceil = \left\lfloor \frac{2n + 1}{3} \right\rfloor.$$
*Combined with Paleta's Proposition `p:extremal` ($C_{3q}$, $\Gamma_q$, $P_{3q+2}$), this gives $M(n) = \lceil (2n-1)/3 \rceil$ for EVERY $n \ge 2$, sharpens Proposition `p:bounds` to $R(\Gamma, C) \le \min\{\lfloor(2n+1)/3\rfloor, 2\gamma(\Gamma) + 1\}$, and sharpens Corollary `c:spread-order` for every non-star-forest to $\sigma_R(\Gamma) \le \min\{\lfloor(2n+1)/3\rfloor - 2, 2\gamma(\Gamma) - 1\}$.*

### Proof (Auxiliary Component-Swap Minimality)
If $\{u, v\} \cap C = \varnothing$, then $r = 0$. Otherwise assume $u \in C$, $v \notin C$, let $H = \Gamma - uv$, and let $D \in \operatorname{PC}(H)$ minimize $|C \triangle D|$. Partition $V(\Gamma)$ into four disjoint sets:
$$A = C \setminus D,\qquad B = D \setminus C,\qquad I = C \cap D,\qquad U = V \setminus (C \cup D),\qquad q := |A|.$$
1. **Bijection $\pi: A \xrightarrow{\sim} B \setminus \{v\}$.** Every $a \in A$ lies outside $D$ and is uniquely dominated in $H$ by a vertex $\pi(a) \in D$. Since $C$ is independent in $\Gamma$, $\pi(a) \notin C$, so $\pi(a) \in B$. Moreover $\pi(a) \neq v$: $uv \notin E(H)$, and no $a \in A \setminus \{u\}$ is adjacent to $v$ in $\Gamma$ because $u$ is already the unique neighbor of $v$ in $C$. Conversely, every $b \in B \setminus \{v\}$ is uniquely dominated in $\Gamma$ by $c(b) \in C$, with $bc(b) \in E(H)$ (since $b \neq v$); since $D$ is independent in $H$, $c(b) \in A$ and $\pi(c(b)) = b$. Uniqueness of $c(b)$ makes $\pi$ injective, hence a bijection. Setting $\delta := \mathbf{1}_{v \in B} \in \{0, 1\}$, we obtain $|B| = q + \delta$ and $|C \triangle D| = 2q + \delta$. If $\delta = 0$, then $v \in U$ and its unique neighbor $d(v) \in D$ in $H$ cannot lie in $I \subseteq C$ (since $v$ has no neighbor in $C$ in $H$), so $d(v) \in B = \pi(A)$ and $a_0 := \pi^{-1}(d(v)) \in A$ is well-defined.
2. **Bipartite coupling on $U \setminus \{v\}$.** Every $z \in U \setminus \{v\}$ has a unique neighbor $c(z) \in C$ in $H$ and a unique neighbor $d(z) \in D$ in $H$. If $c(z) \in I \subseteq D$ then $d(z) = c(z)$ by uniqueness, and vice versa. Hence either $c(z) = d(z) \in I$, or both $c(z) \in A$ and $d(z) \in B$.
3. **Auxiliary multigraph $\mathcal{G}$ and component-swap contradiction.** Define $\mathcal{G}$ on vertex set $W = A$ with root $r_0 = a_0$ (if $\delta = 0$), or $W = A \cup \{v\}$ with root $r_0 = v$ (if $\delta = 1$). For each $z \in U \setminus \{v\}$ with $c(z) \in A, d(z) \in B$, add an edge $e_z$ connecting $c(z)$ to $\pi^{-1}(d(z))$ (if $d(z) \neq v$) or to $v$ (if $d(z) = v$). Suppose $\mathcal{G}$ has a nonempty union of connected components $S \subseteq W \setminus \{r_0\}$ (so $S \subseteq A$). Put $D' := (D \setminus \pi(S)) \cup S$. Then:
   - $D'$ is independent in $H$ ($S \subseteq C$ and $D \setminus \pi(S) \subseteq D$ are independent, and any $H$-edge from $a \in S$ to $D$ must hit $\pi(a) \in \pi(S)$).
   - Every $w \in V \setminus D'$ has $|N_H(w) \cap D'| = 1$: for $w \in A \setminus S$ it is $\pi(w)$; for $w \in \pi(S)$ it is $\pi^{-1}(w)$; for $w = v$ (when $\delta = 0$) it is $d(v) = \pi(a_0) \in D \setminus \pi(S)$ (since $a_0 \notin S$ and $N_H(v) \cap C = \varnothing$); for $w \in U \setminus \{v\}$ either $c(w) = d(w) \in I \subseteq D'$, or $d(w) = v \in D'$ (forcing $c(w) \notin S$ as $e_w$ joins $c(w)$ to $r_0 = v$), or $c(w)$ and $\pi^{-1}(d(w))$ lie in the same component of $\mathcal{G}$ so $c(w) \in S \iff d(w) \in \pi(S)$.
   - Hence $D' \in \operatorname{PC}(H)$ with $|C \triangle D'| = |C \triangle D| - 2|S| < |C \triangle D|$, contradicting optimality of $D$!
4. **Connectivity and exact counting.** Therefore $\mathcal{G}$ is connected on $|W| = q + \delta$ vertices, so $|U \setminus \{v\}| \ge |E(\mathcal{G})| \ge |W| - 1 = q + \delta - 1$. In both cases ($\delta = 0$ adds $v \in U$; $\delta = 1$ has $v \notin U$), we obtain $|U| \ge q$, hence
   $$n = |I| + |A| + |B| + |U| \ge 3q + \delta \implies 2q + \delta \le \left\lfloor \frac{2n + 1}{3} \right\rfloor = \left\lceil \frac{2n - 1}{3} \right\rceil.$$
   Furthermore, equality at $n = 3m$ ($\delta = 0$) or $n = 3m + 1$ ($\delta = 1$) forces $I = \varnothing$, $|U| = q = m$, and $\mathcal{G}$ to be a tree! $\square$

---

## Theorem 2 — Resolution of Open Problem 3: Linearly Unbounded Repair Spread $\sigma_R$

**Theorem 2.** *For every integer $r \ge 1$, construct $\Gamma_{4, r}^{(5)}$ on $n = 4 + 5r$ vertices by taking a base $K_4$ on $\{x, v_1, v_2, v_3\}$ and attaching $r$ vertex-disjoint 5-vertex gadgets $G_i = \{a_i, b_i, b'_i, b''_i, c_i\}$ ($1 \le i \le r$) where $\{b_i, b'_i, b''_i, c_i\} \cong K_4$ and $a_i$ is adjacent to $\{x, b_i, b'_i, b''_i\}$. Then $\Gamma_{4, r}^{(5)}$ is connected, admits exactly $1 + 3^{r+1}$ perfect codes (each of size $\gamma = r + 1$), is fully edge-repairable, and satisfies:*
$$R_{\min}(\Gamma_{4, r}^{(5)}) = 2,\qquad R_{\max}(\Gamma_{4, r}^{(5)}) = 2r + 2,\qquad \sigma_R(\Gamma_{4, r}^{(5)}) = 2r = 2\gamma - 2 = \frac{2}{5}(n - 4).$$
*In particular, $\sigma_R(\Gamma)$ is unbounded among connected fully edge-repairable graphs and comes within 1 of the universal domination ceiling $2\gamma - 1$.*

### Proof Sketch
- **Exact code classification:** Every code picks exactly one vertex in the base $K_4$ and one vertex in each gadget's $K_4$: if $x \in C$, then $a_i$ is already covered by $x$, so $b_i, b'_i, b''_i$ cannot be chosen and $c_i$ is forced for all $i$, yielding the unique code $C_x = \{x, c_1, \dots, c_r\}$. If $v_j \in C$ ($j \in \{1, 2, 3\}$), then $a_i$ is not covered by $v_j$ and cannot be chosen without leaving $c_i$ uncovered, so each gadget independently chooses any of $\{b_i, b'_i, b''_i\}$ ($3^{r+1}$ codes).
- **$R(\Gamma_{4,r}^{(5)}, C_{v_j, \mathbf{b}}) = 2$:** Deleting any edge in the base $K_4$ is repaired at cost $2$ by swapping $v_j$ to the third vertex $v_k \notin e$ (leaving all gadgets untouched); deleting any edge in gadget $G_i$ is repaired at cost $2$ by swapping $b_i$ to a third $b^*_i \in \{b_i, b'_i, b''_i\} \setminus e$ (always available since there are 3 choices and at most 2 endpoints!).
- **$R(\Gamma_{4,r}^{(5)}, C_x) = 2r + 2$:** Deleting the base edge $x v_1$ prevents any code containing $x$ (since $v_1$ would be uncovered) or $v_1$ (since $v_2, v_3$ force uniqueness and $x$ cannot be covered by any $a_i$ without leaving $c_i$ uncovered), so every repair has the form $C_{v_2, \mathbf{b}}$ or $C_{v_3, \mathbf{b}}$, completely disjoint from $C_x$ — exact cost $2(r + 1) = 2r + 2$. $\square$

---

## Theorem 3 — Resolution of Open Problem 4: Connected Irreparable $d$-Regular Graphs for Every $d \ge 3$

**Theorem 3.** *Among connected $d$-regular graphs admitting perfect codes:*
- *For $d = 2$, only $C_{3q}$ admits a perfect code, and every $C_{3q}$ is fully edge-repairable ($B(C_{3q}) = \varnothing$).*
- *For EVERY integer $d \ge 3$, there exists a connected $d$-regular graph $G_d$ admitting perfect codes with $B(G_d) \neq \varnothing$ (bondage number $b(G_d) = 1$, $R_{\max}(G_d) = \infty$):*
  - **$d = 3$ ($n = 12$, $m = 18$):** Two $K_4 - e$ blocks $\{0,1,2,3\}$ (missing $23$) and $\{4,5,6,7\}$ (missing $67$) plus center $\{8,9,10,11\}$ with edges $89, 8(10), 8(11), 9(10), 92, (10)3, (11)6, (11)7$. Exactly 4 perfect codes ($\{0,4,8\}, \{0,5,8\}, \{1,4,8\}, \{1,5,8\}$) and $|B(G_3)| = 5$ bad edges.
  - **$d = 4$ ($n = 15$, $m = 30$):** Two 5-vertex blocks $\{0,1,2,3,4\}$ and $\{5,6,7,8,9\}$ (first two vertices universal, last three independent) plus center $\{10,11,12,13,14\}$ with $10$ adjacent to $11..14$ and cross-neighborhoods $11:\{2,3,7\}$, $12:\{3,4,8\}$, $13:\{4,7,9\}$, $14:\{2,8,9\}$. Exactly 4 perfect codes ($\{0,5,10\}, \{0,6,10\}, \{1,5,10\}, \{1,6,10\}$) and $|B(G_4)| = 6$ bad edges.
  - **ALL $d \ge 5$ ($n = 2(d + 1)$, $k = d - 1 \ge 4$):** Two blocks $A = \{u, v\} \cup X$ and $B = \{u', v'\} \cup Y$ ($|X| = |Y| = k$), with $u, v$ universal in $A$, $u', v'$ universal in $B$, $X \cong Y \cong K_k - C_k$, and cross-edges $x_i y_i, x_i y_{(i+1)\bmod k}$. Every $x_i \in X$ satisfies $N[x_i] \cap N[w] \neq \varnothing$ for EVERY $w \in V(G_d)$: for $w \in A$ via $u$, for $w \in \{u', v'\}$ via $y_i$, and for $w = y_j \in Y$ because $C_k$ is triangle-free for $k \ge 4$ (so no $y_j \notin \{y_i, y_{i+1}\}$ can miss both $y_i$ and $y_{i+1}$ in $Y \cong K_k - C_k$!). By symmetry the same holds for all $y_j \in Y$. Since $|C| = n/(d+1) = 2$ requires two disjoint closed neighborhoods, $\operatorname{PC}(G_d) = \{\{u,u'\}, \{u,v'\}, \{v,u'\}, \{v,v'\}\}$ and by Paleta's Corollary `c:regular-bondage`, $B(G_d) = \{uv, u'v'\} \neq \varnothing$! $\square$

---

## Verification & Artifacts

- **Exact zero-float verifier:** `python -W error contributions/2026-12-02_perfect_code_repair_sharp/src/verify_perfect_code_repair_sharp.py`
  - Exhaustively checks all labelled graphs on $n = 2..5$ (`2,872` auxiliary component-swap invariant checks), extremal witnesses $C_{3q}, \Gamma_q, P_{3q+2}$ for $q = 1..5$, unbounded spread instances $\Gamma_{4,r}^{(5)}$ for $r = 1, 2, 3$ ($n = 9, 14, 19$), exhaustive $d$-regular irreparable cases $d = 3..7$, and universal packing-block certificate for $d = 5..30$.
  - Certificate SHA-256: `878c6361c39ee9e24e0c852dcc944137a5baf95f8235abd100acbdef8d5a18ac` (`certificates/perfect_code_repair_sharp_cert.json`).
- **Lean 4.36.0 formalization:** `lean -DwarningAsError=true contributions/2026-12-02_perfect_code_repair_sharp/lean/PerfectCodeRepairSharp.lean`
  - `12/12` theorems verified, `0 sorry`, `0 warnings`, `0 Classical.choice` (`[propext, Quot.sound]` only).
