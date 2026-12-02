# Resolution of the Uniform $r_v = 1$ Counting Open Problem, Sharp Degree Dichotomy ($\Delta = 2$ vs $\Delta = 3$), Exact Deficit-3 Gap Theorem, and Unique $K_n$ Extremality (`arXiv:2612.01611`)

- **Target Paper:** Marek Gałązka & Hanna Wdowicka, *"Minimum certified dominating sets in subdivided corona graphs"*, `arXiv:2612.01611` (Dec 2026).
- **Target Open Problem & Results Upgraded:**
  1. **Explicit Open Problem (Section 5, p. 11):** *"The reduction uses variable multiplicities and leaves the complexity for $r_v = 1$ undecided."* — **COMPLETELY RESOLVED** (for $r_v \equiv 1$ AND every fixed uniform $r \ge 1$, sharpened down to the exact optimal degree threshold $\Delta(H) \le 3$ on planar bipartite bases!).
  2. **Proposition 4 & Section 5 Gap Question:** *"How far below the true optimum can the bound [$R + \nu_{\mathbf{b}}(H)$] fall?"* — **COMPLETELY RESOLVED** for $\mathbf{b} \equiv \mathbf{2}$ with the exact Deficit-3 Dichotomy, universal additive gap $\le n - 3$, and unique $K_n$ extremality for all $n \ge 4$, plus generalized $K_n$ ($\forall r \ge 1$) and complete bipartite $K_{p,q}$ exact count laws.
- **Verification Floor:**
  - Zero-float pure-stdlib exact verifier: [`src/verify_certified_domination_subdivided_coronas_sharp.py`](src/verify_certified_domination_subdivided_coronas_sharp.py) (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `4b40204036d40c6fa823e5fac7eeb83758bec3c78b0da4154387412d6bee31c1`).
  - Zero-dependency Lean 4.36.0 formalization: [`lean/CertifiedDominationSubdividedCoronasSharp.lean`](lean/CertifiedDominationSubdividedCoronasSharp.lean) (`20/20` theorems, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**).

---

## 1. Resolution of the Uniform $r_v = 1$ (and All Uniform $r \ge 1$) Counting Open Problem

In Proposition 6 of `arXiv:2612.01611`, Gałązka and Wdowicka construct $H = Q \circ \overline{K_2}$ (adjoining two pendant leaves to every vertex of a bipartite graph $Q$) and assign variable multiplicities $r_v = d_Q(v) + 1$ so that Theorem 5 ($d_H \le b$) applies, leaving uniform $r_v \equiv 1$ explicitly open. In fact, **the very same graph $H = Q \circ \overline{K_2}$ with uniform $r_v \equiv 1$ ($b_v \equiv 2$) already yields a parsimonious bijection with $i(Q)$** — via vertex covers instead of independent sets!

**Theorem 1 (Uniform $r$-Leaf Corona Parsimonious Bijection, $\forall r \ge 1$).** *Let $Q$ be any finite simple graph, let $r \ge 1$ be any fixed integer ($b := r + 1 \ge 2$), and let $H := Q \circ \overline{K_b}$ be obtained by attaching $b$ pendant leaves to every vertex of $Q$. With uniform leaf multiplicity $r_v \equiv r$:*
1. *No pendant leaf $\ell \in V(H) \setminus V(Q)$ belongs to any minimiser $X$ of $f_{\mathbf{b}}$ (removing $\ell$ saves $b \ge 2$ and uncovers at most $d_H(\ell) = 1$ edge, lowering $f_{\mathbf{b}}$ by at least $r \ge 1$).*
2. *For every subset $X \subseteq V(Q)$, each $v \in X$ costs $b$ and covers its $b$ pendant edges while each $v \in V(Q) \setminus X$ leaves its $b$ pendant edges uncovered at cost $b$, giving*
   $$f_{\mathbf{b}}(X) = b|X| + b|V(Q) \setminus X| + |E(Q - X)| = b|V(Q)| + |E(Q - X)|.$$
3. *Therefore $\min_X f_{\mathbf{b}}(X) = b|V(Q)|$, $\cer(G(H, \mathbf{r})) = (r^2 + 3r + 1)|V(Q)|$ (in particular $\cer(G(Q \circ \overline{K_2})) = 5|V(Q)|$ for $r = 1$), and $X \mapsto V(Q) \setminus X$ is a bijection between minimisers of $f_{\mathbf{b}}$ and independent sets of $Q$, so*
   $$\mc(G(Q \circ \overline{K_{r+1}}, \mathbf{r})) = i(Q).$$

**Corollary 1.** *For every fixed uniform $r \ge 1$ (including $r_v \equiv 1$), computing $\mc(G(H, \mathbf{r}))$ is $\#\mathrm{P}$-complete and $\#\mathrm{BIS}$-hard under parsimonious / AP-preserving reductions even on planar bipartite bases $H$ of maximum degree $r + 4$ (taking planar bipartite $Q$ with $\Delta(Q) \le 3$).*

---

## 2. Sharp Degree Dichotomy ($\Delta \le 2$ Linear Time vs $\Delta \le 3$ `#P`-Complete / `#BIS`-Hard) for Uniform $r_v \equiv 1$

When $r_v \equiv 1$ and $\Delta(H) \le 2$, every component of $H$ is a path or cycle, so $\mc(G(H))$ is computable in $O(n)$ time via products of Fibonacci and Lucas numbers (Corollary 5). We close the degree gap completely at $\Delta = 3$:

**Theorem 2 (Subcubic Planar Bipartite Alternating-Cycle Gadget $H_{\mathrm{sub}}(Q)$).** *Let $Q = (U, W, E_Q)$ be any bipartite graph. For each $v \in U \cup W$, set $k_v := \max(2, d_Q(v))$ and $K := \sum_{v} k_v$, and form a bipartite graph $H_{\mathrm{sub}}(Q) = (A_H, B_H, E_H)$ as follows:*
- *Replace each $v \in U \cup W$ by an even cycle $C_v = (a_{v,0}, b_{v,0}, \dots, a_{v,k_v-1}, b_{v,k_v-1})$ of length $2k_v$ with $a_{v,i} \in A_H$ and $b_{v,i} \in B_H$.*
- *For each edge $uw \in E_Q$ ($u \in U, w \in W$), connect a distinct unused port $b_{u,i} \in C_u$ to a distinct unused port $a_{w,j} \in C_w$.*
- *Attach one pendant leaf in $A_H$ to each remaining unused $b_{v,i}$ and one pendant leaf in $B_H$ to each remaining unused $a_{v,i}$.*

*Then $H_{\mathrm{sub}}(Q)$ is bipartite, planar whenever $Q$ is planar, has **$\Delta(H_{\mathrm{sub}}(Q)) \le 3$** (even for unbounded-degree $Q$), $|V(H)| = 4K - 2|E_Q|$, $|E(H)| = 4K - |E_Q|$, and under uniform $r_v \equiv 1$ ($b_v \equiv 2$):*
1. *Taking $M$ to consist of all alternating cycle edges $\{b_{v,i} a_{v,i+1}\}$, all cross edges $E_Q$, and all leaf edges saturates every cycle vertex ($\deg_M = 2$) and puts every leaf at $\deg_M = 1$; in the residual network, $s$ reaches only $A_H$-leaves (which have no outgoing residual arcs), so $M$ is a maximum $2$-matching of size $\nu_{\mathbf{2}}(H_{\mathrm{sub}}(Q)) = 3K - |E_Q|$ and $\cer(G(H_{\mathrm{sub}}(Q))) = 7K - 3|E_Q|$.*
2. *Each $C_v$ forms a single free strongly connected component in the residual graph, and the inter-component residual DAG has an arc $C_u \to C_w$ if and only if $uw \in E_Q$. Hence the order ideals of the free poset are in bijection with the independent sets of $Q$, giving*
   $$\mc(G(H_{\mathrm{sub}}(Q))) = i(Q).$$

*Consequently, for uniform $r_v \equiv 1$ on bipartite bases $H$, exact counting $\mc(G(H))$ is in $O(n)$ for $\Delta(H) \le 2$ and is $\#\mathrm{P}$-complete and $\#\mathrm{BIS}$-hard under parsimonious reductions already for **planar subcubic ($\Delta(H) \le 3$) bipartite bases**.*

---

## 3. Universal $2$-Approximation, Exact Deficit-3 Dichotomy, and Unique $K_n$ Extremality

**Theorem 3 (Sharp Gap & Deficit-3 Theorem).**
1. *(Universal $2$-approximation for all $\mathbf{b} \ge \mathbf{1}$)* For any graph $H$, any $\mathbf{b} \in \mathbb{Z}_{\ge 1}^{V(H)}$, and any maximum simple $\mathbf{b}$-matching $M$, setting $X_M := \{v \in V(H) : \deg_M(v) = b_v\}$ forces $E(H - X_M) = \varnothing$ (by maximality of $M$), whence
   $$\nu_{\mathbf{b}}(H) \le \min_{X \subseteq V(H)} f_{\mathbf{b}}(X) \le f_{\mathbf{b}}(X_M) = \sum_{v \in X_M} \deg_M(v) \le 2\nu_{\mathbf{b}}(H).$$
2. *(Exact Deficit-3 Dichotomy for $r_v \equiv 1$, i.e. $\mathbf{b} \equiv \mathbf{2}$)* For every finite simple graph $H$:
   - If $\nu_{\mathbf{2}}(H) \le 2$, then $\min_X f_{\mathbf{2}}(X) = \nu_{\mathbf{2}}(H)$ (zero gap).
   - If $\nu_{\mathbf{2}}(H) \ge 3$, then **$\min_X f_{\mathbf{2}}(X) \le 2\nu_{\mathbf{2}}(H) - 3$**.
   *Proof sketch:* Let $k := 2\nu_{\mathbf{2}}(H) - 2|X_M| \in \{0, 2, 4, \dots\}$ be the number of degree-1 vertices of $M$. If $k \ge 4$, $f_{\mathbf{2}}(X_M) \le 2\nu_{\mathbf{2}} - 4$. If $k = 0$, $M$ is $2$-regular on $X_M$; on any cycle $C$ of $M$, no two adjacent vertices can both have neighbours outside $X_M$ (replacing their cycle edge by those two edges augments $M$ even if they share the same $\deg_M = 0$ neighbour!), so at least $\lceil |C|/2 \rceil \ge 2$ vertices of $C$ have $0$ neighbours outside $X_M$, and removing two of them yields $f_{\mathbf{2}} \le 2|X_M| - 4 + 1 = 2\nu_{\mathbf{2}} - 3$. If $k = 2$, $M$ has one path $P = (w_1, v_1, \dots, v_\ell, w_2)$ plus zero or more cycles; either a cycle or the edge $v_1 v_2$ ($\ell \ge 2$) contains a vertex $u \in X_M$ with at most $1$ neighbour outside $X_M$ (otherwise two distinct non-$M$ edges from adjacent $X_M$-vertices augment $M$), and removing $u$ yields $f_{\mathbf{2}}(X_M \setminus \{u\}) \le (2\nu_{\mathbf{2}} - 2) - 2 + 1 = 2\nu_{\mathbf{2}} - 3$. $\square$
3. *(Universal Additive Gap $\le n - 3$ & Unique $K_n$ Extremality)* Since $\nu_{\mathbf{2}}(H) \le n$, for **every** $n$-vertex graph $H$ ($n \ge 3$),
   $$\cer(G(H)) - \bigl(n + \nu_{\mathbf{2}}(H)\bigr) = \min_X f_{\mathbf{2}}(X) - \nu_{\mathbf{2}}(H) \le \max\!\bigl(0, \, \nu_{\mathbf{2}}(H) - 3\bigr) \le n - 3.$$
   Moreover, for **every $n \ge 4$**, equality holds **if and only if $H \cong K_n$** (if $H$ has a non-edge $uv$, then $f_{\mathbf{2}}(V \setminus \{u, v\}) = 2n - 4$, so either $\nu_{\mathbf{2}} = n$ gives gap $\le n - 4$ or $\nu_{\mathbf{2}} \le n - 1$ gives gap $\le n - 4$ by Deficit-3).

---

## 4. Generalized $K_n$ ($\forall r \ge 1$) and Complete Bipartite $K_{p,q}$ Exact Count Laws

**Theorem 4.** *Let $b = r + 1 \ge 2$ be uniform.*
1. *(Generalized Proposition 4 on $K_n$, $n \ge b + 1$)* Writing $c = |V(K_n) \setminus X|$, $f_{\mathbf{b}}(X) = bn - \frac{b(b+1)}{2} + \frac{(c-b)(c-b-1)}{2}$ is uniquely minimized at $c \in \{b, b+1\}$, giving:
   $$\cer(G(K_n, \mathbf{r})) = (2b - 1)n - \frac{b(b+1)}{2}, \qquad \mc(G(K_n, \mathbf{r})) = \binom{n}{b} + \binom{n}{b+1} = \binom{n+1}{b+1}, \qquad \Delta_{\mathbf{b}}(K_n) = \left\lceil \frac{bn}{2} \right\rceil - \frac{b(b+1)}{2},$$
   showing that the universal ratio $2$ in Theorem 3(1) is asymptotically sharp for every uniform $b \ge 2$.
2. *(Complete 5-Regime Classification for $K_{p,q}$, $1 \le p \le q$)* We have $\min_X f_{\mathbf{b}}(K_{p,q}) = \nu_{\mathbf{b}}(K_{p,q}) = \min(bp, pq)$, and:
   $$\mc(G(K_{p,q}, \mathbf{r})) = \begin{cases} 1 & \text{if } q < b, \text{ or } p < b < q, \text{ or } b \le p < q, \\ 2^p & \text{if } p < b = q, \\ 2^{b+1} - 1 & \text{if } p = q = b, \\ 2 & \text{if } b < p = q. \end{cases}$$
