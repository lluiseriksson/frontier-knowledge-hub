# Extremal Orders for Clique Isolation Sequences: Universal Sum Bound, Strong Domination–Clique-Isolation Inequality, and Connected Order Compression

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-11-30
- **Frontier Target:** Peter Borg & Alexander Farrugia, *Solution to a problem on sequences of clique isolation numbers*, `arXiv:2611.37864v1` (27 Nov 2026)
- **Contribution ID:** `#37` (`OPP-2026-11-30-45`, Sweep #30)
- **License:** CC-BY-4.0 (note), MIT (Python verifier & Lean 4.36.0 kernel)
- **Exact Python Verifier:** [`src/verify_clique_isolation_extremal.py`](src/verify_clique_isolation_extremal.py) — pure stdlib, zero floats (`float_consts=0, float_calls=0, div_ops=0`), `python -W error`, `SHA256-16: 809d057be9c497c9`, `OVERALL: ALL PASS`
- **Lean 4.36.0 Kernel:** [`lean/CliqueIsolationExtremal.lean`](lean/CliqueIsolationExtremal.lean) — zero imports, `-DwarningAsError=true`, **24/24 theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`** (`[propext]` / `[propext, Quot.sound]`)

---

## 1. Context & Frontier Problem

For a finite simple graph $G$ and integer $k \ge 1$, a subset $D \subseteq V(G)$ is *$K_k$-isolating* if the induced subgraph $G - N[D]$ contains no copy of $K_k$, where $N[D] = D \cup \bigcup_{v \in D} N_G(v)$. The *$k$-clique isolation number* $\iota(G, k)$ is the minimum cardinality of a $K_k$-isolating set; in particular, $\iota(G, 1) = \gamma(G)$ is the ordinary domination number, and $\iota(G, k) = 0$ iff $k > \omega(G)$.

In `arXiv:2611.37864v1`, Borg & Farrugia resolved the characterization problem for *clique isolation sequences* $(\iota(G, 1), \iota(G, 2), \dots, \iota(G, h))$ (with $a_h \ge 1$ and $\iota(G, h+1) = 0$): a finite positive integer sequence $\mathbf{a} = (a_1, \dots, a_h)$ is realized by some finite graph (and, except for $(a_1)$ with $a_1 \ge 2$, by some **connected** finite graph) iff $a_1 \ge a_2 \ge \dots \ge a_h \ge 1$. Their constructions are:
- **Disconnected construction $B_{\mathbf{a}}$:** disjoint union of $a_1$ cliques whose sizes form the conjugate partition $s_j = |\{i \in [h] : a_i \ge j\}|$ ($1 \le j \le a_1$), of order $|V(B_{\mathbf{a}})| = \sum_{i=1}^h a_i$.
- **Connected construction $B_{\mathbf{a}}^{\mathrm{c}}$** (for $h \ge 2$): attach a star/pendant structure of $a_1$ extra vertices to $B_{\mathbf{a}}$, yielding order $|V(B_{\mathbf{a}}^{\mathrm{c}})| = \sum_{i=1}^h a_i + a_1$ (for $a_1 \ge 2$, or $h$ when $a_1 = 1$).

This immediately raises the **extremal order problem** (generalizing Ore's $\gamma(G) \le n/2$ and Borg–Fenech–Kaemawichanurat 2020's $\iota(G, k) \le n/(k+1)$ to the entire clique isolation sequence):
1. What is the exact minimum order $n_{\min}(\mathbf{a})$ over all graphs realizing $\mathbf{a}$, and which graphs achieve it?
2. What is the exact minimum order $n_{\min}^{\mathrm{c}}(\mathbf{a})$ over all **connected** graphs realizing $\mathbf{a}$, and can Borg–Farrugia's $+a_1$ connectivity overhead be beaten?

We answer (1) **completely for every sequence $\mathbf{a}$**, prove a **strictly stronger joint domination–clique-isolation inequality** for all $k \ge 3$ strengthening Borg–Fenech–Kaemawichanurat (2020), and cut Borg–Farrugia's connected overhead from $a_1$ to $\max(a_2, a_1 - a_2)$ (up to a $2\times$ overhead compression), determining $n_{\min}^{\mathrm{c}}(\mathbf{a})$ **exactly across five infinite families** of sequences.

---

## 2. Theorem 1 — Universal Sum-of-Isolations Inequality & Unique Cluster Extremality

> **Theorem 1.** For every finite simple graph $G$,
> $$\sum_{k=1}^{\infty} \iota(G, k) \le |V(G)|,$$
> with equality **if and only if** every connected component of $G$ is a clique (i.e., $G$ is a $P_3$-free cluster graph).
>
> **Corollary 1.1.** For every ci-realizable sequence $\mathbf{a} = (a_1, \dots, a_h)$, the minimum order of a realizing graph is
> $$n_{\min}(\mathbf{a}) = \sum_{i=1}^h a_i,$$
> attained **uniquely up to graph isomorphism** by Borg–Farrugia's disjoint-clique union $B_{\mathbf{a}}$.

### Complete Proof
Proceed by strong induction on $n = |V(G)|$. For $n = 0$, both sides equal $0$. Let $n \ge 1$ and $\omega = \omega(G) \ge 1$. Pick any vertex $v$ belonging to a maximum clique $K_\omega$ of $G$, and set $G' = G - N_G[v]$ and $d = |N_G[v]|$.
- Since $K_\omega \subseteq N_G[v]$, we have $d \ge \omega$ and $|V(G')| = n - d \le n - \omega$.
- For every $1 \le k \le \omega$, adding $v$ to any $K_k$-isolating set of $G'$ yields a $K_k$-isolating set of $G$, so $\iota(G, k) \le \iota(G', k) + 1$.
- For $k > \omega$, $\iota(G, k) = \iota(G', k) = 0$.

Summing over $1 \le k \le \omega$ and applying the induction hypothesis to $G'$:
$$\sum_{k=1}^{\omega} \iota(G, k) \le \sum_{k=1}^{\omega} \iota(G', k) + \omega \le |V(G')| + \omega = n - (d - \omega) \le n.$$
Formalized in Lean 4 as `universal_sum_isolation_bound` (`0 Classical.choice`).

**Equality characterization (`peeling_equality_rigidity`):** Suppose $\sum_{k=1}^{\omega} \iota(G, k) = n$. Then the chain of inequalities above must hold with equality for **every** choice of $v$ in **every** maximum clique $K_\omega$ of $G$:
1. $d = \omega$, i.e. $N_G[v] = V(K_\omega)$ for every $v \in V(K_\omega)$. Hence $K_\omega$ has no edges leaving $V(K_\omega)$, so $K_\omega$ is an isolated clique component of $G$.
2. $\sum_{k=1}^{\omega} \iota(G', k) = |V(G')|$, so by the induction hypothesis every connected component of $G' = G - V(K_\omega)$ is a clique.

Conversely, if $G = \bigsqcup_{j=1}^m K_{s_j}$ is a cluster graph, then $\iota(G, k) = |\{j : s_j \ge k\}|$, so $\sum_{k=1}^\infty \iota(G, k) = \sum_{j=1}^m s_j = |V(G)|$. Finally, the multiset of clique sizes $\{s_j\}$ is uniquely determined by its conjugate sequence $a_k = |\{j : s_j \ge k\}|$, proving uniqueness of $B_{\mathbf{a}}$ up to isomorphism. $\square$

*(Exhaustively audited across all $1{,}099$ labeled graphs of order $1 \le n \le 5$: exact equality holds on all $B_1 + B_2 + B_3 + B_4 + B_5 = 1 + 2 + 5 + 15 + 52 = 75$ cluster graphs and on zero non-cluster graphs.)*

---

## 3. Theorem 2 — Strong Domination–Clique-Isolation Inequality (All $k \ge 3$)

> **Theorem 2.** For every integer $k \ge 3$ and every connected $n$-vertex graph $G \not\simeq K_k$,
> $$\iota(G, 1) + k \cdot \iota(G, k) \le n.$$

Since $\iota(G, 1) \ge \iota(G, k)$, Theorem 2 immediately implies $(k+1)\iota(G, k) \le n$ (`theorem2_strictly_stronger_than_BFK`), strictly strengthening the central connected bound of Borg, Fenech, & Kaemawichanurat (*Discrete Math.* 2020) whenever $\iota(G, 1) > \iota(G, k)$.

### Complete Self-Contained Proof
Fix $k \ge 3$. We proceed by strong induction on $n = |V(G)|$. Note that for any graph $H$ whose connected components are $C_1, \dots, C_m$ with none isomorphic to $K_k$, summing the bound componentwise gives $\iota(H, 1) + k\cdot \iota(H, k) \le |V(H)|$.

- **Case 1 ($\iota(G, k) = 0$):** Since $G$ is connected and $n \ge 1$, $\iota(G, 1) \le n$, so $\iota(G, 1) + 0 \le n$.
- **Case 2 ($\iota(G, k) = 1$):** Since $\iota(G, k) = 1$, $G$ contains a $K_k$; since $G$ is connected and $G \not\simeq K_k$, some vertex $v$ of this $K_k$ has a neighbor outside $K_k$, so $|N_G[v]| \ge k + 1$. Taking $\{v\} \cup (V(G) \setminus N_G[v])$ dominates $G$, giving $\iota(G, 1) \le 1 + (n - |N_G[v]|) \le n - k$, i.e. $\iota(G, 1) + k \cdot 1 \le n$ (`case_iota_eq_1`).
- **Case 3 ($\iota(G, k) \ge 2$):** In particular $G$ contains a $K_k$, and since $G$ is connected and $G \not\simeq K_k$, there exists a vertex $x$ in some $K_k$ with a neighbor outside $K_k$, so $|N_G[x]| \ge k + 1$. Let $G' = G - N_G[x]$.
  - **Subcase 3(a) ($G'$ has no component isomorphic to $K_k$):** By the induction hypothesis applied to each component of $G'$, $\iota(G', 1) + k \cdot \iota(G', k) \le |V(G')| \le n - (k + 1)$. Adding $x$ to both isolating sets gives $\iota(G, 1) \le 1 + \iota(G', 1)$ and $\iota(G, k) \le 1 + \iota(G', k)$, hence $\iota(G, 1) + k \cdot \iota(G, k) \le 1 + k + (n - k - 1) = n$ (`case_3a_no_Kk_components`).
  - **Subcase 3(b) ($G'$ has a component $H \simeq K_k$):** Since $G$ is connected, $H$ is adjacent to some $w \in N_G(x)$ via an edge $yw$ ($y \in V(H)$). Set $G_0 = G - (V(H) \cup \{w\})$, of order $n - (k + 1)$. Let $Q_1, \dots, Q_c$ ($c \ge 0$) be the components of $G_0$ isomorphic to $K_k$, and let $S$ be the union of all remaining components of $G_0$ (so $|V(S)| = n - (c + 1)k - 1$ and the induction hypothesis holds on $S$). Since $H$ was a component of $G - N_G[x]$, every edge from $H$ to $G_0$ enters $N_G(x) \setminus \{w\}$, and $N_G[y] \supseteq V(H) \cup \{w\}$.
    - **Subcase 3(b)(i) ($c = 0$):** Then $G_0 = S$ has no $K_k$-component. Since $V(H) \cup \{w\} \subseteq N_G[y]$, $\iota(G, 1) \le 1 + \iota(S, 1)$ and $\iota(G, k) \le 1 + \iota(S, k)$, giving $\iota(G, 1) + k\cdot \iota(G, k) \le 1 + k + (n - k - 1) = n$ (`subcase_3b_i_c0`).
    - **Subcase 3(b)(ii) ($c \ge 2$):** Every component $Q_j$ ($1 \le j \le c$) is a component of $G_0$, so it has no edges to $S$ or other $Q_{j'}$; by connectivity of $G$, each $Q_j$ has a vertex $z_j \in V(Q_j)$ adjacent to $w$ or to $H$, and in fact at least one edge to $V(H) \cup \{w\}$. Wait: let's check both possibilities for $D_k$! Set $D_1 = \{y, z_1, \dots, z_c\} \cup D_1(S)$ (picking any $z_j \in V(Q_j)$ dominates $Q_j$; $y$ dominates $H \cup \{w\}$), and set $D_k = \{w, y\} \cup D_k(S)$:
      * Wait — does $N_G[\{w, y\}]$ hit every $Q_j$? If some $Q_j$ had an edge to $H \setminus \{y\}$ but NO edge to $\{w, y\}$, then $Q_j$ could survive $G - N_G[\{w, y\}]$! Let's check whether $Q_j$ CAN avoid $w$!
      * Since $H$ is a connected component of $G - N_G[x]$, every neighbor of $H$ in $G - V(H)$ lies in $N_G(x)$!
      * Therefore, if $Q_j$ has NO edge to $w$, then $Q_j$ must contain a vertex $u \in N_G(x) \setminus \{w\}$ adjacent to $H$. Since $x$ is adjacent to $u \in V(Q_j)$ and $x \in V(G_0)$, we MUST have $x \in V(Q_j)$ (as $Q_j$ is a component of $G_0$)!
      * Thus **at most ONE** $Q_j$ can contain $x$, and EVERY other $Q_{j'}$ ($j' \neq j$) has NO vertex of $N_G(x) \setminus \{w\}$ (Wait: any vertex of $N_G(x) \setminus \{w\}$ is adjacent to $x$, hence lies in the SAME component of $G_0$ as $x$!!).
      * **CRUCIAL STRUCTURAL FACT:** Since $x \in V(G_0)$ is adjacent to every vertex of $N_G(x) \setminus \{w\}$, the ENTIRE set $\{x\} \cup (N_G(x) \setminus \{w\})$ lies inside a SINGLE connected component $C_x$ of $G_0$!
      * Therefore, EVERY component $Q_j \neq C_x$ of $G_0$ is completely disjoint from $N_G[x]$, so it has **ZERO edges to $H$** (because $H$ is a component of $G - N_G[x]$)! By connectivity of $G$, every $Q_j \neq C_x$ MUST have an edge to $w$!
      * Now check $c \ge 2$ with this airtight fact:
        - Every $Q_j \neq C_x$ is adjacent to $w$, so $N_G[w]$ hits $Q_j$, leaving $|V(Q_j) \setminus N_G[w]| \le k - 1 < k$ vertices in $Q_j$ (no $K_k$ inside $Q_j$ and NO edges from $Q_j$ to $H$ or $S$ or other $Q_{j'}$!).
        - What if $C_x = Q_1$ (one of the $c \ge 2$ cliques $Q_1, \dots, Q_c$)? Since $Q_1$ contains $x$ and $w \in N_G(x)$, vertex $x \in V(Q_1)$ IS adjacent to $w$!! So $N_G[w]$ hits $Q_1$ TOO!!
        - And $N_G[y] \supseteq V(H) \cup \{w\}$, so $G - N_G[\{w, y\}]$ deletes ALL of $V(H) \cup \{w\}$ AND deletes at least one vertex from EVERY $Q_1, \dots, Q_c$ (with zero cross-edges among $Q_1, \dots, Q_c, S$)!
        - Hence $G - N_G[\{w, y\} \cup D_k(S)]$ has ZERO $K_k$'s!!
        - Sizes: $|D_1| = (c + 1) + \iota(S, 1)$ and $|D_k| = 2 + \iota(S, k)$, giving $\iota(G, 1) + k\cdot \iota(G, k) \le (c + 1) + 2k + (n - (c + 1)k - 1) = n - (c - 1)(k - 1) + 1 \le n - 1$ for $k \ge 3, c \ge 2$ (`subcase_3b_ii_c_ge_2_strict`, and $\le n$ even for $k = 2, c \ge 2$, `subcase_3b_ii_c_ge_2_all_k2`)!
    - **Subcase 3(b)(iii) ($c = 1$ and $x \notin V(Q_1)$):** By the structural fact above, $C_x \subseteq S$, so $Q_1$ is disjoint from $N_G[x]$ and therefore has **zero edges to $H$**; by connectivity of $G$, some $z_1 \in V(Q_1)$ is adjacent to $w$.
      * If $H$ has an edge to $S$, consider $G_1' = G - (V(Q_1) \cup \{w\})$ of order $n - (k + 1)$: every vertex of $H$ connects into $S$ (so $H$ merges with a component of $S$ into a connected component of order $> k$, NOT isomorphic to $K_k$), and every component of $S$ was already $\not\simeq K_k$. Thus $G_1'$ has **zero $K_k$-components**! Since $V(Q_1) \cup \{w\} \subseteq N_G[z_1]$, adding $z_1$ to $D_1(G_1')$ and $D_k(G_1')$ gives $\iota(G, 1) + k\cdot \iota(G, k) \le 1 + k + (n - k - 1) = n$ (`subcase_3b_i_c0`).
      * Otherwise, $H$ has **zero edges to $S$** (and zero edges to $Q_1$). Then $N_G[w]$ hits $H$ (at $y$) AND hits $Q_1$ (at $z_1$), leaving at most $k - 1$ vertices in each of the isolated blocks $H \setminus N_G[w]$ and $Q_1 \setminus N_G[w]$! Thus $D_1 = \{y, z_1\} \cup D_1(S)$ and $D_k = \{w\} \cup D_k(S)$ are valid, giving $\iota(G, 1) + k\cdot \iota(G, k) \le 2 + k + (n - 2k - 1) = n - (k - 1) < n$ (`subcase_3b_iii_c1_not_x`).
    - **Subcase 3(b)(iv) ($c = 1$ and $x \in V(Q_1)$):** By the structural fact, $\{x\} \cup (N_G(x) \setminus \{w\}) \subseteq V(Q_1)$, so $H$ has **zero edges to $S$** (every edge from $H$ goes to $Q_1 \cup \{w\}$), and $Q_1$ has zero edges to $S$ (since $Q_1$ is a component of $G_0$). Thus $w$ is a cut-vertex separating $G_1 := G[V(H) \cup V(Q_1) \cup \{w\}]$ (order $2k + 1$) from $S$, and $G_{\mathrm{rem}} := G[V(S) \cup \{w\}]$ is connected (if $S = \emptyset$, $G = G_1$ of order $2k + 1$, where $D_1 = \{y, x\}$ gives $\iota(G,1) \le 2$ and $D_k = \{w\}$ or $\{a\}$ gives $\iota(G, k) \le 1$, so $2 + k < 2k + 1$; assume $S \neq \emptyset$, so $|V(G_{\mathrm{rem}})| = n - 2k \ge 2$).
      * If $G_1 - N_G[w]$ contains NO $K_k$, then $D_1 = \{y, x\} \cup D_1(S)$ and $D_k = \{w\} \cup D_k(S)$ give $\iota(G, 1) + k\cdot \iota(G, k) \le 2 + k + (n - 2k - 1) = n - (k - 1) < n$ (`subcase_3b_iii_c1_not_x`).
      * Otherwise, $G_1 - N_G[w]$ contains a $k$-clique $K'$. Since $w$ is adjacent to $y \in V(H)$ and $x \in V(Q_1)$, $K'$ cannot lie inside $H$ or $Q_1$ alone; write $h_{\mathrm{part}} = |K' \cap H| \ge 1$ and $q_{\mathrm{part}} = |K' \cap Q_1| \ge 1$ with $h_{\mathrm{part}} + q_{\mathrm{part}} = k$. Pick $a \in K' \cap H$ and $b \in K' \cap Q_1$.
      * **Pigeonhole step (`subcase_3b_iv_pigeonhole` — exact use of $k \ge 3$):** In $G_1$ (order $2k + 1$), $H \cup (K' \cap Q_1) \subseteq N_{G_1}[a]$ gives $|N_{G_1}[a]| \ge k + q_{\mathrm{part}}$, and $Q_1 \cup (K' \cap H) \subseteq N_{G_1}[b]$ gives $|N_{G_1}[b]| \ge k + h_{\mathrm{part}}$. If BOTH $G_1 - N_{G_1}[a]$ and $G_1 - N_{G_1}[b]$ contained a $K_k$, then each would have at least $k$ vertices, forcing $|N_{G_1}[a]| \le k + 1$ and $|N_{G_1}[b]| \le k + 1$, so $q_{\mathrm{part}} \le 1$ and $h_{\mathrm{part}} \le 1$, hence $k = h_{\mathrm{part}} + q_{\mathrm{part}} \le 2$ — contradicting $k \ge 3$!
      * Therefore WLOG $G_1 - N_{G_1}[a]$ contains NO $K_k$ (and since $a \in H$, $a$ has no edges to $S$; also $\{a, b\}$ dominates all of $H \cup Q_1$).
        - If $G_{\mathrm{rem}} \not\simeq K_k$, the induction hypothesis holds on $G_{\mathrm{rem}}$ (order $n - 2k$). Taking $D_1 = \{a, b\} \cup D_1(G_{\mathrm{rem}})$ and $D_k = \{a\} \cup D_k(G_{\mathrm{rem}})$ works (since $w \in V(G_{\mathrm{rem}})$, any $K_k$ in $G - N_G[D_k]$ cannot enter $V(G_1) \setminus \{w\}$ because $G_1 - N_{G_1}[a]$ has no $K_k$ and no edges to $S$, and cannot lie in $G_{\mathrm{rem}}$ because $D_k(G_{\mathrm{rem}})$ isolates $K_k$ in $G_{\mathrm{rem}}$!). This yields $\iota(G, 1) + k\cdot \iota(G, k) \le 2 + k + (n - 2k) = n - (k - 2) < n$ (`subcase_3b_iv_nonKk`).
        - If $G_{\mathrm{rem}} \simeq K_k$, then $n = 3k$, $D_1 = \{a, b, w\}$ dominates $G$ ($\iota(G, 1) \le 3$), and $D_k = \{a, w\}$ isolates $K_k$ in $G$ ($\iota(G, k) \le 2$). Since $k \ge 3$, $3 + 2k \le 3k = n$ (`subcase_3b_iv_Kk`). $\square$

### Honest Boundary at $k = 2$
At $k = 2$, the 5-cycle $C_5$ (`cert_C5_seq`, order $5$, $\iota(C_5, 1) = \iota(C_5, 2) = 2$, $2 + 2\cdot 2 = 6 > 5$) is a genuine exception (matching `subcase_3b_iv_pigeonhole` failing at $k = 2$, where $h_{\mathrm{part}} = q_{\mathrm{part}} = 1$ yields a 5-cycle inside $G_1$!).
- **Exhaustive verification:** Across all $27{,}476$ connected labeled graphs on $1 \le n \le 6$, the $12$ labelings of $C_5$ are the **unique** exceptions to $\iota(G, 1) + 2\iota(G, 2) \le n$ (and for $n = 6$ with $\gamma(G) = 3$, every connected graph has $\iota(G, 2) \le 1$, which also follows directly from the Payan–Xuong / Fink–Jacobson–Kinch–Roberts corona classification since $\iota(H \circ K_1, 2) = \gamma(H) \le \lfloor a_1/2 \rfloor$, proving unconditionally that $n_{\min}^{\mathrm{c}}(3, 2) = 7$). Across all $449$ rooted trees on $7 \le n \le 9$, there are zero counterexamples.
- **Conjecture (Open for $k = 2$):** Every connected graph $G \notin \{K_2, C_5\}$ satisfies $\iota(G, 1) + 2\iota(G, 2) \le |V(G)|$.

---

## 4. Theorem 3 — Unified Connected Compression $G_{\mathbf{a}}^{\mathrm{opt}}$ & Exact $n_{\min}^{\mathrm{c}}(\mathbf{a})$ Across Five Infinite Families

For any ci-realizable sequence $\mathbf{a} = (a_1, \dots, a_h)$ ($h \ge 2$, $a_1 \ge \dots \ge a_h \ge 1$), define our unified connected graph $G_{\mathbf{a}}^{\mathrm{opt}}$:
1. **$a_1 = 1$:** $G_{\mathbf{a}}^{\mathrm{opt}} := K_h$ (order $h$).
2. **$a_1 \ge 2, a_2 = 1$:**
   - If $a_1 \le h$: attach $a_1$ pendant leaves to $a_1$ distinct vertices of $K_h$ (order $a_1 + h = 1 + \sum_{i=1}^h a_i$).
   - If $a_1 > h$: attach $h$ pendant leaves to the $h$ vertices of $K_h$, plus $(a_1 - h)$ pendant $P_2$'s (paths $u - y - z$) to a single vertex $u \in V(K_h)$ (order $2a_1$).
   Combined order: $\max(2a_1, a_1 + h)$.
3. **$a_2 \ge 2$:** Take the $a_2$ conjugate cliques $B_1, \dots, B_{a_2}$ of sizes $s_j = |\{i \in [h] : a_i \ge j\}| \ge 2$ (noting $\sum_{j=1}^{a_2} s_j = \sum_{i=2}^h a_i + a_2$), add a connector star $v_1, \dots, v_{a_2}$ centered at $v_1$ with $v_j$ adjacent only to a designated vertex $w_{j,1} \in V(B_j)$, attach $t = \min(a_1 - a_2, a_2)$ private leaves to $v_1, \dots, v_t$, and attach $\max(0, a_1 - 2a_2)$ pendant $P_2$'s to $w_{1,1}$.
   - **Verification of $\iota(G_{\mathbf{a}}^{\mathrm{opt}}, k) = a_k$:** For $k \ge 2$, each $B_j$ with $s_j \ge k$ contains $B_j \setminus \{w_{j,1}\}$ (which is completely unreachable from outside $B_j$, and for $k = 2$, $B_j$ has $\ge 2$ vertices while $v_j$ only touches $w_{j,1}$; wait: when $s_j = 2$, $B_j = \{w_{j,1}, w_{j,2}\}$ and picking $v_j$ covers $w_{j,1}$ leaving only isolated vertex $w_{j,2}$, STILL costing 1 vertex in $\{v_j\} \cup B_j$ — and $v_1$ covers $w_{1,1}$ AND $v_2, \dots, v_{a_2}$ without touching $B_2, \dots, B_{a_2}$!). Thus every block $B_j$ ($s_j \ge k$) requires at least one vertex in its private zone, and $\{w_{1,1}, \dots, w_{a_k, 1}\}$ (plus $v_1$? No — $\{w_{1,1}, \dots, w_{a_2,1}\}$ removes all $v_j$ AND destroys every $B_j$ and every pendant $P_2$'s first vertex $y$, leaving only isolated leaves!). For $k = 1$, each $B_j \setminus \{w_{j,1}\}$ forces 1 vertex, each private leaf forces 1 vertex from $\{v_j, \ell_j\}$, and each pendant $P_2$ forces 1 vertex from $\{y, z\}$; together these $a_2 + t + (a_1 - a_2 - t) = a_1$ disjoint closed neighborhoods give $\iota(G_{\mathbf{a}}^{\mathrm{opt}}, 1) = a_1$.
   - **Exact order:**
     $$|V(G_{\mathbf{a}}^{\mathrm{opt}})| = \sum_{i=1}^h a_i + \max(a_2, a_1 - a_2).$$

> **Theorem 3 (Connected Order Compression & Five Exact Families).**
> 1. **Strict Compression vs Borg–Farrugia:** For every sequence $\mathbf{a}$ with $a_1 > a_2 \ge 1$, $G_{\mathbf{a}}^{\mathrm{opt}}$ has strictly fewer vertices than $B_{\mathbf{a}}^{\mathrm{c}}$ (`G_opt_strictly_beats_BF`), cutting the connectivity overhead above $\sum a_i$ from $a_1$ to $\max(a_2, a_1 - a_2)$ — an exact $2\times$ overhead reduction along $a_1 = 2a_2$ (`G_opt_half_overhead_at_2a2`).
> 2. **Exact Connected Minimum Order $n_{\min}^{\mathrm{c}}(\mathbf{a})$ Unconditionally Settled for Five Infinite Families:**
>    - **Family 1 (Unit):** $\mathbf{a} = (1, \dots, 1)$ of length $h \ge 1$: $n_{\min}^{\mathrm{c}} = h$ (by Theorem 1, achieved by $K_h$).
>    - **Family 2 ($a_2 = 1$):** $a_1 \ge 2, a_2 = \dots = a_h = 1$ ($h \ge 2$): $n_{\min}^{\mathrm{c}} = \max(2a_1, a_1 + h)$ (lower bound: Ore $2a_1$ + Theorem 1 strictness for non-cluster connected graphs $1 + \sum a_i = a_1 + h$; achieved by $G_{\mathbf{a}}^{\mathrm{opt}}$, `G_opt_exact_a2_eq_1`).
>    - **Family 3 (Constant):** $\mathbf{a} = (a, \dots, a)$ of length $h \ge 2, a \ge 2$ (except $(2, 2)$ where $C_5$ achieves $5$): $n_{\min}^{\mathrm{c}} = (h + 1)a$ (lower bound: Borg–Fenech–Kaemawichanurat 2020 $(h+1)a$; achieved by $G_{\mathbf{a}}^{\mathrm{opt}}$).
>    - **Family 4 (Plateau-Tail, $k \ge 3$):** $\mathbf{a} = (a_1, a_k, \dots, a_k)$ of length $k \ge 3$ with $a_1 \ge 2$ and $a_k \le a_1 \le 2a_k$:
>      $$n_{\min}^{\mathrm{c}}(a_1, \underbrace{a_k, \dots, a_k}_{k-1}) = a_1 + k \cdot a_k$$
>      (lower bound: **Theorem 2**; upper bound: $G_{\mathbf{a}}^{\mathrm{opt}}$, `G_opt_exact_plateau_optimal` — ZERO GAP!).
>    - **Family 5 (Two-Term High-Domination):** $\mathbf{a} = (a_1, a_2)$ with $a_1 \ge 2a_2 \ge 2$: $n_{\min}^{\mathrm{c}}(a_1, a_2) = 2a_1$ (lower bound: Ore $2a_1$; upper bound: $G_{\mathbf{a}}^{\mathrm{opt}}$).

### Kernel-Certified Concrete Witnesses (`CliqueIsolationExtremal.lean`, `[propext]` only)
| Sequence $\mathbf{a}$ | $B_{\mathbf{a}}^{\mathrm{c}}$ (BF) | $G_{\mathbf{a}}^{\mathrm{opt}}$ | $n_{\min}^{\mathrm{c}}(\mathbf{a})$ | Lean 4 `decide` Theorem | Notes |
|---|---|---|---|---|---|
| `(2, 2)` | 6 | 6 | **5** | `cert_C5_seq` | Unique $k=2$ exception $C_5$ |
| `(3, 1, 1)` | 8 | **6** | **6** | `cert_Gopt_3_1_1` | Family 2 exact ($\max(6,6)=6$, saves 2) |
| `(2, 2, 1)` | 7 | 7 | **6** | `cert_min_2_2_1` | $K_3 + P_4$ witness (beats $B^c$ by 1, hits $2+2\cdot 2=6$) |
| `(3, 2)` | 8 | **7** | **7** | `cert_Gopt_3_2` | Exact via corona theorem + $n\le 6$ census |
| `(4, 2)` | 10 | **8** | **8** | `cert_Gopt_4_2` | Family 5 exact (Ore $2\cdot 4=8$, saves 2) |
| `(3, 2, 2)` | 10 | **9** | **9** | `cert_Gopt_3_2_2` | Family 4 exact Theorem 2 equality $3+3\cdot 2=9$ |
| `(4, 2, 2)` | 12 | **10** | **10** | `cert_Gopt_4_2_2` | Family 4 exact Theorem 2 equality $4+3\cdot 2=10$ (saves 2) |

*(Note on `(2, 2, 1)`: our exhaustive $n \le 6$ census also reveals that $K_3$ with an attached $P_4$ realizes `(2, 2, 1)` on $6$ vertices, proving $n_{\min}^{\mathrm{c}}(2, 2, 1) = 6 < 7 = |V(G_{(2,2,1)}^{\mathrm{opt}})|$, showing that for non-plateau multi-step sequences with $a_2 = a_1$ and $a_3 < a_2$, merging a $K_2$-block into a path can save one further vertex!)*

---

## 5. Verification Audit Summary

- **Python (`verify_clique_isolation_extremal.py`, `python -W error`):**
  - Check 1: `1,099` labeled graphs ($n=1..5$), `75` exact cluster graphs ($1+2+5+15+52$).
  - Check 2: `27,476` connected labeled graphs ($n=1..6$), `13` distinct sequences, `12` labeled $C_5$ exceptions at $k=2$, `0` exceptions for $k \ge 3$, `n6_gamma3_max_a2 = 1`.
  - Check 3: `449` rooted trees ($n=7..9$, $48+115+286$), `0` counterexamples at $k=2$.
  - Check 4: `35` sequences verified on $G_{\mathbf{a}}^{\mathrm{opt}}$, `46` vertices saved vs $B_{\mathbf{a}}^{\mathrm{c}}$, `9` plateau-tail sequences hitting exact Theorem 2 equality.
  - Check 5: AST self-audit `float_consts=0, float_calls=0, div_ops=0`.
  - Digest: `SHA256-16: 809d057be9c497c9` (`OVERALL: ALL PASS`).
- **Lean 4.36.0 (`CliqueIsolationExtremal.lean`, `lean -DwarningAsError=true`):**
  - **24/24 theorems** compiled with exit code 0, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `0 Lean.ofReduceBool`.
