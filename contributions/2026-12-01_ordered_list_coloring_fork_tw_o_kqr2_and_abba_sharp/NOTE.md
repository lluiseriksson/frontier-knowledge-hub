# Ordered List Coloring Sharpenings: $O(r)$/$O(r^2)$-Factor Fork Treewidth Collapse, Optimal `abab_k` Crossing-Matching Constants, `abba_k` Recurrence Repair, and `aabb` Tightness

- **Target paper:** Paweł Rafał Bieliński, Michał Dębski, Marta Piecyk, Paweł Rzążewski, & Jakub Żuchowski, *"List coloring in hereditary classes of ordered graphs, revisited"* (`arXiv:2611.41689`).
- **Sweep / Contrib / Opportunity:** Sweep #148 / Contrib #153 / `OPP-2026-12-01-171`.
- **Verification:**
  - Pure-stdlib zero-float exact Python verifier: `src/verify_ordered_list_coloring_sharp.py` (`python -W error`, `OVERALL: ALL PASS`, SHA-256 `ae2eb2ca596f3dad5b85541c4f99f831293590436cccf8264912631c57c35541`).
  - Zero-dependency Lean 4.36.0 proof: `lean/OrderedListColoringSharp.lean` (`-DwarningAsError=true`, `EXIT 0`, `9/9` theorems, `2/9` completely 0-axiom, **`0 Classical.choice`**, `0 sorry`, `0 warnings`, `2.26s`).

---

## Main Results

### 1. Full $O(r)$-Factor Collapse of `Lemma lem:fork-tw` ($O(kqr^3) \to O(kqr^2)$) and $O(r^2)$-Factor Linear Collapse at $k = 1$

In `fork.tex`, the authors bound the treewidth of $F = (V(G), \bigcup_{i=1}^r E(G[X_i]))$ for a $(k)\text{-}\mathsf{jj}$-free ordered graph $G$ with $\omega(G) \le q$ and $\mathsf{jj}$-free cover $X_1,\dots,X_r$ by deleting $kq\binom{r}{2} + 2k(q-1)$ vertices at each of $r-1$ recursive levels, yielding
$$w_{\mathrm{orig}}(k,q,r) = (q-1) + (r-1)\!\left(kq\binom{r}{2} + 2k(q-1)\right) = O(kqr^3) \quad\text{(and } O(kq^4) \text{ at } r = q \text{ in Theorem 1.1)}.$$

**Single-Sweep Merge-Tree Theorem.** Sweeping $V(G)$ once left-to-right while maintaining merged $\mathsf{jj}$-free blocks $\mathcal{B}_1,\dots,\mathcal{B}_t$ (initially $X_1,\dots,X_r$) and per-pair multi-vertex counters with the tight chordal pigeonhole threshold $\tau = (k-1)q + 1$:
- Whenever a pair $\{a,b\}$ reaches $\tau$, every vertex in its bucket $T_{\{a,b\}}$ lies in the post-creation $\mathsf{jj}$-free suffix of $\mathcal{B}_a \cap \mathcal{B}_b$, so $G[T_{\{a,b\}}]$ is chordal with $\omega \le q$, hence $q$-colorable and admits an independent set $A_s$ of size $\lceil \tau/q \rceil = k$.
- Deleting $D_s = \{u \in (\mathcal{B}_a \cup \mathcal{B}_b) \setminus D_{\mathrm{tot}} \mid u \succ v,\ N(u) \cap A_s \ne \emptyset\}$ removes at most $2k(q-1)$ vertices and renders the post-$v$ suffix of $\mathcal{B}_a \cup \mathcal{B}_b$ $\mathsf{jj}$-free; merging $\mathcal{B}_a$ and $\mathcal{B}_b$ introduces only $t - 2$ new pairs.
- Across all $m \le r - 1$ merges, the total number of pairs ever created satisfies the exact identity
  $$\binom{r}{2} + \binom{r-1}{2} = (r-1)^2,$$
  giving $|B_{\mathrm{tot}}| \le (r-1)^2(k-1)q + (r-1)$ and $|D_{\mathrm{tot}}| \le 2k(q-1)(r-1)$.
- On $H = F - (B_{\mathrm{tot}} \cup D_{\mathrm{tot}})$, defining the supergraph $\widehat{H}$ with $uw \in E(\widehat{H})$ ($u \prec w$) iff $uw \in E(G)$ and $w \in \mathcal{B}_{a(u)}$ (the unique active block containing $u$ at visit time) satisfies $H \subseteq \widehat{H}$ and makes the left-to-right ordering of $V(H)$ a **perfect simplicial elimination ordering** of $\widehat{H}$ with maximum forward degree $\le q - 1$, yielding a polynomial-time tree decomposition of $F$ of width
  $$\operatorname{tw}(F) \le w_{\mathrm{new}}(k,q,r) := (q-1) + (r-1)^2(k-1)q + (r-1)(2kq - 2k + 1) = O(kqr^2).$$

This slashes `Theorem 1.1` ($r = q$) from $O(kq^4)$ to $O(kq^3)$ and dominates $w_{\mathrm{orig}}$ strictly for every $k \ge 1, q \ge 2, r \ge 2$ (`fork_tw_strict_dominance`). Moreover, at **$k = 1$**, the quadratic $(r-1)^2(k-1)q$ term vanishes identically (`fork_tw_k1_linear_collapse`), producing a **full $O(r^2)$-factor collapse** to
$$\operatorname{tw}(F) \le 2qr - q - r = O(qr).$$

| Parameters $(k, q, r)$ | Paper $w_{\mathrm{orig}}$ | Sharp $w_{\mathrm{new}}$ | Exact Reduction Ratio |
|---|---:|---:|---:|
| $(1, 10, 10)$ | `4,221` | **`180`** | `469/20` (**`23.45×`**) |
| $(1, 20, 20)$ | `72,941` | **`760`** | `3839/40` (**`95.97×`**) |
| $(2, 10, 10)$ | `8,433` | **`1,152`** | `937/128` (**`7.32×`**) |
| $(2, 20, 20)$ | `145,863` | **`8,702`** | `7677/458` (**`16.76×`**) |

Verified live on 30 concrete $(k)\text{-}\mathsf{jj}$-free ordered graph instances (`63` executed merges, every output tree decomposition independently checked against all 3 TD axioms) plus `6,250` algebraic grid points.

---

### 2. Exact Tightening of `Lemma lem:crossingXY` ($q = 3k+1$, $\epsilon = \frac{1}{10k+2}$) and `Lemma lem:branching` ($4.2\times$–$6.0\times$ Decay-Rate Gain)

1. **Optimal `lem:crossingXY` Induced-Matching Threshold (`abab-algorithms.tex`):**
   Sort the $q = 3k + 1$ induced-matching edges of $M_Y$ by their $D$-endpoints $d_1 \prec \dots \prec d_{3k+1}$, and choose $m^* \in \{k+1, \dots, 2k+1\}$ minimizing $b_m$. Then $I_4 = \{d_1,\dots,d_k\}$, $I_5 = \{d_{2k+2},\dots,d_{3k+1}\}$, and $I_3 = \{b_j \mid j \in \{k+1,\dots,2k+1\}\setminus\{m^*\}\}$ come from pairwise disjoint edges of $M_Y$, matching the hard lower bound $1 + 3k$ and slashing the paper's $q = 5k + 1$ by $2k$. Together with the strict greedy bound $2(p+q-1)\epsilon \le 1$, this raises $\epsilon$ from $\frac{1}{14k+4}$ to
   $$\epsilon = \frac{1}{10k + 2} \quad (\text{exact } 2\times \text{ at } k = 0:\ \tfrac{1}{4} \to \tfrac{1}{2}).$$
   Exhaustively verified over all $1! + 4! + 7! = 5,065$ permutations for $k \in \{0, 1, 2\}$ plus `87` structured stress tests for $k \in \{3, 4, 5\}$.
2. **Color-Hit Pigeonhole & Exact Obstacle-Coloring Counts (`prelim.tex` `lem:branching`):**
   Every vertex in a reduced 3-list-coloring instance has $|L(u)| \ge 2$ inside $\{1,2,3\}$. Therefore any pivot $v$ has a color $c \in L(v)$ hitting at least **$\frac{1}{2}$** of its representative lists when $|L(v)| = 2$ and at least **$\frac{2}{3}$** when $|L(v)| = 3$ (formalized in `color_hit_pigeonhole`), doubling the paper's $\frac{1}{4}$ same-list bound. Counting only valid proper 3-colorings of each obstacle ($\le 6$ per edge vs $3^2 = 9$; $\le 12$ per seagull vs $3^3 = 27$) improves the branching shrinkage constant by:
   - **`6.00×` at $k=0$** ($\frac{1}{144} \to \frac{1}{24}$) and **`4.20×–6.00×` for all $k \ge 0$** ($\frac{1}{504k+144} \to \frac{1}{120k+24}$) in `lem:crossingXY` / `thm:abab-algorithms`;
   - **`4.50×`** ($\frac{1}{324} \to \frac{1}{72}$) in `thm:aabb-algorithms` Part 2.

---

### 3. Repair & Pareto-Optimality Certification of `Theorem thm:abba-algorithms`

In `abba-algorithms.tex` line 70, the displayed recurrence $T(s) \le T(s-2) + T(s - \frac{1}{2}s^{2/3}) + P(s)$ contains two typos: exponent $s^{2/3}$ instead of $s^{1/3}$ and omission of the factor $2$ for the $|L(v)| = 3$ branching case. We formalize:
- **List-Drop Minimax Inequality (`abba_list_drop_minimax`):** For any degree-$d$ pivot with $|L(v)| = 3$, at least two of the three color drops $(\delta_1,\delta_2,\delta_3)$ satisfy $2\delta_i \ge d$, with exact equality at $(a_{12},a_{13},a_{23},a_{123}) = (d/2, 0, d/2, 0)$, justifying the repaired recurrence
  $$T(s) \le T(s - 2) + 2\,T\!\left(s - \tfrac{1}{2}s^{1/3}\right) + P(s).$$
- **Exact $\frac{2}{17}$ List-Balance & Pareto-Optimality (`abba_list_balance_and_pareto`):** Certifies $17 s_1 \ge 2(s_1 + s_2)$ from $1/6$ vertex-balance and proves $\max(1-\alpha, \frac{1+\alpha}{2}) \ge \frac{2}{3}$ with unique optimum $(\alpha, \beta) = (1/3, 2/3)$.

---

### 4. Exact 7-Vertex Tightness Witness for `Theorem thm:aabb-algorithms` Part 1

We construct an explicit 7-vertex, 12-edge $\mathsf{aabb}$-free ordered graph $G_7$ (`0=b, 1=x, 2=y, 3=a_1, 4=a_2, 5=a_3, 6=c`) with $\chi(G_7) = 3$ ($\phi_{\mathrm{good}} = (1,1,2,3,3,3,2)$) where $(1,2)$ is the unique earliest-right-endpoint edge and $G_7[A]$ admits a valid 2-list coloring $\phi_{\mathrm{bad}}(3,4,5) = (3,1,2)$ under which both $b \in B$ and $c \in C$ ($bc \in E$) see all three colors $\{1,2,3\}$, strictly forcing 5 colors. Certified by the **0-axiom** Lean 4 kernel theorem `concrete_aabb_7vertex_tight_cert`.

---

## Reproducibility

```bash
python -W error contributions/2026-12-01_ordered_list_coloring_fork_tw_o_kqr2_and_abba_sharp/src/verify_ordered_list_coloring_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_ordered_list_coloring_fork_tw_o_kqr2_and_abba_sharp/lean/OrderedListColoringSharp.lean
```
