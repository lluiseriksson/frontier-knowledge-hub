# Sharp Planar & Sparse Asymmetric Depth Bounds (Resolving Open Question 2), Even-Order Defect Bound, and Independent Audit of the 37-Vertex Extremal Conference Graph (`arXiv:2612.05515`)

- **Target Paper:** Tatiana Jajcayová and Ján Pastorek, *Maximal asymmetric depth of graphs*, `arXiv:2612.05515` (`math.CO` / `math.GR`)
- **Date:** 2026-12-04
- **Verification Artifacts:**
  - Pure-stdlib zero-float exact verifier: [`src/verify_maximal_asymmetric_depth.py`](src/verify_maximal_asymmetric_depth.py) — `OVERALL: ALL PASS` (`218 ms`, SHA-256 `d95c1180a79f92574b12d9fc0304fb789aa8cf4bcca3980ada624da408c3a912`)
  - Certificate: [`certificates/maximal_asymmetric_depth_cert.json`](certificates/maximal_asymmetric_depth_cert.json)
  - Constructive Lean 4.36.0 formalization: [`lean/MaximalAsymmetricDepth.lean`](lean/MaximalAsymmetricDepth.lean) — **20/20 theorems**, `-DwarningAsError=true`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, **`4` axiom-free**

---

## Executive Summary of Four Major Results & Independent Audit

`arXiv:2612.05515` proves the universal bound $d(\Gamma) \le \frac{n-1}{2}$ (equality iff $\Gamma$ is a conference graph), exhibits a 37-vertex asymmetric conference graph $\Gamma$ attaining $d(\Gamma) = 18$ (and 74 order-36 graphs attaining $d = 17$), derives sparse bounds $d(\Gamma) \le 4c - \Theta(1/n)$ for $s \le cn - \beta$ (and $12 - \Theta(1/n)$ for planar graphs), and concludes with **Open Question 1** (even orders $n < 36$) and **Open Question 2** (whether sparse graphs can attain Theorem 5 / Corollary 3).

We **completely resolve Open Question 2 negatively** for planar graphs and all half-integer sparse densities $c \in \frac{1}{2}\mathbb{Z}_{\ge 1}$ (for all large $n$), establish an **exact degree-defect necessary condition** for Open Question 1, and perform a **100% pure-stdlib independent audit** of the 37-vertex extremal graph $\Gamma$, its complement $\Gamma^C$, and all 74 order-36 subgraphs:

### 1. Theorem 1 — Sharp Universal Planar Asymmetric Depth Bound (`d(Gamma) <= 9` Always, Cutting Corollary `c:planar` by `25%`!)
Corollary `c:planar` of `arXiv:2612.05515` gives $d(\Gamma) \le \frac{12n-24}{n} - \frac{8(3n-6)^2}{n^2(n-1)} = 12 - \Theta(1/n)$. We prove via a 5-line bipartite-Euler argument that **EVERY simple planar graph $\Gamma$ of ANY order $n \ge 2$** satisfies:
$$d(\Gamma) \le \min_{u \ne v} \Delta_{uv} \le 9!!$$
- **Case $\delta(\Gamma) \le 4$:** From $d_1 + (n-1) d_2 \le 6n - 12$, necessarily $d_2 \le 5$, so $\Delta_{u_1 u_2} \le d_1 + d_2 \le 4 + 5 = 9$.
- **Case $\delta(\Gamma) = 5$:** If $V_5$ were independent with all neighbors in $B_7 \subseteq V_{\ge 7}$, the bipartite planar subgraph on $(V_5, B_7)$ would satisfy $5|V_5| \le 2(|V_5| + |B_7|) - 4 \implies |B_7| \ge \frac{3}{2}|V_5| + 2 > |V_5|$, contradicting global Euler $\sum (d(v) - 6) \le -12$ (which forces $|B_7| + 12 \le |V_5|$)! Hence some 5-vertex $u$ is adjacent to a vertex $v$ of degree $\le 6$, giving $\Delta_{uv} = d(u) + d(v) - 2|N(u)\cap N(v)| - 2 \le 5 + 6 - 2 = 9$!
- **Exact Crossing Threshold:** Our universal bound `9` strictly beats Corollary `c:planar` for **every $n \ge 30$** (and beats it by $> 1$ for every $n \ge 46$), proving **no planar graph of order $n \ge 30$ can ever attain Corollary `c:planar`**.
- **Tighter Subclass Bounds:** Triangle-free planar graphs ($s \le 2n - 4$) satisfy **$d(\Gamma) \le 6$** (vs `8 - Theta(1/n)`), outerplanar graphs satisfy **$d(\Gamma) \le 4$** (`2×` tighter), and forests/trees satisfy **$d(\Gamma) \le 2$** (`2×` tighter).

### 2. Theorem 2 — Complete Negative Resolution of Open Question 2 for All Half-Integer Densities $c \in \frac{1}{2}\mathbb{Z}_{\ge 1}$
For **every** simple graph $\Gamma$ on $n \ge D + 2$ vertices with $s \le cn - \beta$ ($2c = D \in \mathbb{Z}_{\ge 1}$, $\beta \ge 0$):
- Either $d_1 + d_2 \le 2D - 1 = 4c - 1$ (so $d(\Gamma) \le \Delta_{u_1 u_2} \le 4c - 1$), OR
- $d_1 = d_2 = D$, forcing $\Gamma$ to be $D$-regular ($D \ge 1$), so ANY edge $uv \in E(\Gamma)$ yields $d(\Gamma) \le \Delta_{uv} \le 2D - 2 = 4c - 2$!
- Moreover, whenever $\beta \ge 1$, $d(\Gamma) \le 4c - 2$ holds unconditionally!
- Since Theorem `t:edge_bound` gives $\frac{4(cn-\beta)}{n} - \frac{8(cn-\beta)^2}{n^2(n-1)} > 4c - 1$ for all $n > 4\beta + 8c^2 + 1$ (e.g. $n \ge 2D^2 + 2$ when $\beta = 0$), **no sparse graph of sufficiently large order can ever attain Theorem `t:edge_bound`**.

### 3. Theorem 3 — Exact Degree-Defect Necessary Condition for Open Question 1 (Even Orders $n = 2m$)
Writing $n_l(2m - 1 - n_l) = m(m - 1) - t_l(t_l + 1)$ with $t_l = \max(0, n_l - m, m - 1 - n_l)$, any even-order graph $\Gamma$ ($n = 2m$) attaining $\min_{i < j} \Delta_{ij} = m - 1 = \frac{n}{2} - 1$ must satisfy the exact budget
$$\sum_{l=1}^{2m} t_l(t_l + 1) \le m(m - 1).$$
For every vertex-deleted conference graph $\Gamma - v$ of order $n = 4k$, $\sum \delta_l = 0$ identically, with exact pair distribution **`4k^2` pairs having $\Delta = 2k - 1$** and **`2k(2k - 1)` pairs having $\Delta = 2k$** (at $n = 36$: `324` pairs with $\Delta = 17$ and `306` pairs with $\Delta = 18$, summing to `324·17 + 306·18 = 11,016 = 36·18·17`).

### 4. Theorem 4 — Pure-Stdlib Independent Audit of `arXiv:2612.05515`'s 37-Vertex Extremal Graph & All 74 Order-36 Subgraphs
Decoding the exact `graph6` string of Theorem `t:graph_attaining_bound` (`House of Graphs #53690`) without `nauty`:
- **Exact SRG Verification:** `n = 37`, `333` edges, `18`-regular, $\lambda = 8$ on all edges, $\mu = 9$ on all non-edges, and $\Delta_{ij} = 18$ across all `666` vertex pairs.
- **Zero-Dependency Asymmetry & Non-Self-Complementarity Certificate:** Per-vertex $K_4$-profiles (`625` total $K_4$'s in both $\Gamma$ and $\Gamma^C$, yielding **`29` distinct profiles in $\Gamma$ vs `32` in $\Gamma^C$** — immediately certifying $\Gamma \not\cong \Gamma^C$!) followed by 1-WL color refinement yields **`37 / 37` discrete singleton orbits** in BOTH $\Gamma$ and $\Gamma^C$, proving $|\Aut(\Gamma)| = |\Aut(\Gamma^C)| = 1$ in pure stdlib Python!
- **All 74 Order-36 Subgraphs Independently Certified:** Every single one of the `37 + 37 = 74` vertex-deleted subgraphs $\Gamma - v$ and $\Gamma^C - v$ has `36 / 36` discrete orbits (asymmetric!), exact $\Delta_{ij}$ distribution `{17: 324, 18: 306}`, and **all `74 / 74` sorted $K_4$-profile fingerprints are pairwise distinct** (certifying pairwise non-isomorphism without `nauty`!).
- **Birthday-Collision Audit:** $\binom{37}{20} = 15{,}905{,}368{,}710$ and $\frac{k(k-1)}{2 \cdot 2^{64}} \in (6.857, 6.858)$ (`6.857684...`, confirming line 507's `6.857`).

---

## Lean 4.36.0 Constructive Proof Summary (`20 / 20` Theorems, `0 sorry`, `0 Classical.choice`, `4` Axiom-Free)

| Range | Theorems | Content |
|---|---|---|
| `T1`–`T6` | Sharp Planar & Subclass Bounds | Bipartite-Euler $\delta = 5$ contradiction (`T1`), adjacent $\Delta \le 9$ (`T2`), $\delta \le 4$ forcing $d_1 + d_2 \le 9$ (`T3`), triangle-free planar $\le 6$ (`T4`), forests $\le 2$ (`T5`), strict dominance over Corollary `c:planar` for ALL $n \ge 30$ (`T6`) |
| `T7`–`T10` | Resolution of Open Question 2 | Sparse degree dichotomy (`T7`), $D$-regular adjacent bound $2D - 2$ (`T8`), $\beta \ge 1$ bound $2D - 2$ (`T9`), strict asymptotic dominance over Theorem `t:edge_bound` for $n \ge 2D^2 + 2$ (`T10`) |
| `T11`–`T14` | Even-Order Defect & Deletion Identities | Degree-defect identity $d(2m-1-d) + t(t+1) = m(m-1)$ (`T11`), exact excess budget $m(m-1)$ (`T12`), conference deletion pair count (`T13`) & $\Delta$-sum (`T14`) |
| `T15`–`T16` | Conference Graph Characterization | Quadratic bound $4d(n-1-d) \le (n-1)^2$ (`T15`), exact SRG parameters $\lambda = (n-5)/4, \mu = (n-1)/4$ (`T16`) |
| `T17`–`T20` | **4 Axiom-Free Decidable Certificates** | Exact planar threshold $n = 29 \to 30$ (`T17`), `SRG(37,18,8,9)` & order-36 counts (`T18`), exact rational birthday-collision bracket `6.857 < E < 6.858` (`T19`), 74-subgraph & $n = 6$ planar check (`T20`) |
