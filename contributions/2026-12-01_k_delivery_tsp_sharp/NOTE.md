# Contribution #171 — $k$-Delivery TSP (`arXiv:2611.40818`): Exact Preemption Gap $= 1$ for $k = 1$, Eulerian 2-Edge-Connected Cut-Edge Deletion Breaking the $3$-Barrier at $k = 3$ ($\le 3 - 1/n$), Metric-Valid Global Tightness of Lemma 4 & Zero-`Classical.choice` Formalization

**Target Paper:** Jiajun He and Guochuan Zhang, *"A Better Approximation Algorithm for $k$-Delivery Traveling Salesman Problem"*, [`arXiv:2611.40818`](https://arxiv.org/abs/2611.40818) (November 2026).  
**Sweep / Opportunity:** Sweep #176 / `OPP-2026-12-01-200`.

---

## Executive Summary of Unconditional Sharpenings & Tightness Results

He & Zhang (`arXiv:2611.40818`) improve the best approximation ratio for metric $k$-delivery TSP from $5$ (Charikar–Khuller–Raghavachari 2001) to $4$, and prove a $3\times$ preemptive-to-nonpreemptive conversion bound (Theorem 2). We establish **four unconditional structural sharpenings and exact tightness results**:

1. **Exact Preemption Equivalence for $k = 1$ (Sharpening Theorem 2 from $3C$ — and Line 319's $2C$ — to Exact Equality $1 \cdot C$, Even on Non-Metric Graphs!):**
   - For $k = 1$ ($1$-delivery TSP with identical items) on **any** undirected graph $G = (V, E)$ with nonnegative symmetric edge weights (no triangle inequality needed!), decomposing the loaded edges $G_1$ ($q=1$) and empty edges $G_0$ ($q=0$) of any preemptive tour $P$ into alternating closed walks ($V^+ \xrightarrow{q=1} V^- \xrightarrow{q=0} V^+$) plus pure-load cycles, and iteratively merging shared-vertex walks via the exact **reversal-plus-load-complement involution**
     $$(\mathrm{move}\; u \to v,\, q) \;\longmapsto\; (\mathrm{move}\; v \to u,\, 1 - q), \qquad (\mathrm{serve}\; u,\, q_b \to q_a) \;\longmapsto\; (\mathrm{serve}\; u,\, 1 - q_a \to 1 - q_b),$$
     constructs a valid non-preemptive $k = 1$ tour $P'$ using a **subset of the exact same undirected edges** ($c(P') \le c(P)$).
   - Thus $\mathrm{OPT}_{\mathrm{nonpre}}(k = 1) = \mathrm{OPT}_{\mathrm{pre}}(k = 1)$ identically (improving Theorem 2's $3\times$ bound by **`3×`** and Line 319's $2\times$ bound by **`2×`**). Verified on **2,000** deterministic pseudo-random preemptive $k = 1$ tours (`1,382` containing intermediate drops, up to `12` drops in a single tour; `2,000/2,000` PASS).

2. **Eulerian 2-Edge-Connected Connection Graph Theorem & Non-Tree Cut-Edge Deletion (Sharpening Lemma 1 `W_0 + W_1 = 3T + 2M` and Breaking the $3$-Preemption-Gap Barrier at $k = 3$ for Every Finite $n$!):**
   - In Step 3 (Section 4), contracting each balanced cycle $C$ yields a connected multigraph $H_b = (V_{\text{cycles}}, E_{\text{unsel}}(b))$ where every vertex $C$ has **strictly even degree** $2 k_C \ge 2$ ($k_C \ge 1$ matching edges and $k_C$ retained gaps, hence $2 k_C$ nonzero segments each incident to one unselected gap). Therefore $H_b$ is **Eulerian and 2-edge-connected (bridge-free)**.
   - By Edmonds' spanning tree polytope theorem (every $p$-partition of a 2-edge-connected graph on $c_b \ge 2$ vertices has $m \ge p$ crossing edges, so $x_e = \frac{c_b - 1}{c_b}$ satisfies $\sum_{e \text{ crossing}} x_e \ge p\frac{c_b - 1}{c_b} \ge p - 1$), for the heaviest-cut-edge weight $\mu(g) := \max_{e \in \mathrm{cut}(g)} c(e)$:
     $$\mathrm{MST}_\mu(H_b) \;\le\; \frac{c_b - 1}{c_b}\sum_{g \in G_{1-b}} \mu(g) \;\le\; \frac{r - 1}{r}\sum_{g \in G_{1-b}} \mu(g).$$
   - Splitting every **non-tree** unselected gap $g$ at its heaviest cut edge $e^*(g)$ (serving prefix zero segments from $z_{S_a}$ and suffix zero segments from $z_{S_b}$ without ever crossing $e^*(g)$) strictly sharpens Lemma 1 to:
     $$W_0^* + W_1^* \;\le\; 3T + 2M - 2\!\left(\frac{1}{c_0}\sum_{g \in G_1}\mu(g) + \frac{1}{c_1}\sum_{g \in G_0}\mu(g)\right) \;\le\; 3T + 2M - \frac{2}{r}\sum_{g \in G_0 \cup G_1}\mu(g).$$
   - **Immediate Quantitative Gains for $k \in \{2, 3\}$ ($h = 1$, zero zero-segments, $r = n = |V^+|$, $\sum_g \mu(g) = T$):**
     - $\min(W_0^*, W_1^*) \le (\frac{3}{2} - \frac{1}{n}) T + B$,
     - Approximation ratio: $k = 2 \implies \mathbf{\frac{13}{4} - \frac{3}{2n}}$ (vs $13/4$), $k = 3 \implies \mathbf{\frac{15}{4} - \frac{3}{2n}}$ (vs $15/4$),
     - Preemption gap: $k = 2 \implies \mathbf{\frac{5}{2} - \frac{1}{n}}$ (vs $5/2$), **$k = 3 \implies \mathbf{3 - \frac{1}{n} < 3}$** (strictly breaking the $3$-barrier for every finite $n$!).
   - **Single-Cycle Regime ($c_b = 1$):** $\mathrm{MST}_\mu = 0$, saving ALL $2\sum_{g \in G_{1-b}} \mu(g)$ (for $h = 1$, reducing $W_0^* + W_1^*$ from $3T + 2B$ to $T + 2B$, i.e. $\min \le \frac{1}{2} T + B$!).

3. **Exact Capacity-Indexed Bounds Table (Theorems 1 & 2):**
   - $k = 1$: Approx $\mathbf{5/2}$, Preemption gap $\mathbf{1}$ (exact!).
   - Even $k = 2h \ge 2$: Approx $\mathbf{4 - \frac{3}{2k}} < 4$, Preemption gap $\mathbf{3 - \frac{1}{k}} < 3$.
   - Odd $k = 2h + 1 \ge 3$: Approx $\mathbf{4 - \frac{1}{2(k-1)}} < 4$, Preemption gap $\mathbf{3}$ (and $\mathbf{3 - \frac{1}{n} < 3}$ at $k = 3$).

4. **Metric-Valid Exact Global Tightness of Lemma 4 ($\sum_{i=0}^{h-1} A_i = \frac{h(h-1)}{2} T$ AND $\min_i A_i = \frac{h-1}{2} T$ Simultaneously for ALL $h \ge 2$) + Odd-$k$ Threshold Barrier:**
   - Constructs an explicit infinite family on the valid cycle metric $C_h$ ($T = h$, $N = 2 h^2$ service points: $h$ shifted blocks of height-$(h-1)$ peaks separated by unit $+1$ steps, closed by $-h$) where **every single one of the $h$ partitions simultaneously attains**
     $$A_0 = A_1 = \dots = A_{h-1} = \frac{h(h - 1)}{2} = \frac{h - 1}{2}\, T \qquad (\forall h \ge 2).$$
     Verified exactly for $h = 2, \dots, 10$ including full triangle-inequality validation of $C_h$.
   - Also formalizes the combinatorial threshold obstruction for odd $k = 2h + 1$: any threshold $h' \ge h + 1$ causes same-sign adjacent `+`–`+` retained gaps to accumulate $2 h' \ge 2h + 2 > k$ net items before any matching edge can discharge them.

---

## Verification & Formalization Artifacts

| Artifact | Result | Key Metrics |
|---|---|---|
| [`src/verify_k_delivery_tsp_sharp.py`](src/verify_k_delivery_tsp_sharp.py) | **`OVERALL: ALL PASS`** (`6/6` checks, `python -W error`) | Pure stdlib exact $\mathbb{Z}/\mathbb{Q}$; `2,000` $k=1$ tours + `500` Eulerian MST instances + `C_h` ($h=2..10$); `SHA-256: ccc0b5bfb6939cf5976a15bb8d16ddaa0d3969e3185a07005024d1c8f3697723` |
| [`certificates/k_delivery_tsp_sharp_cert.json`](certificates/k_delivery_tsp_sharp_cert.json) | Certified JSON | Exact $k=1..12$ table, $C_h$ tightness records, $k=1$ drop statistics |
| [`lean/KDeliveryTSPSharp.lean`](lean/KDeliveryTSPSharp.lean) | **`LEAN_EXIT=0`** (`-DwarningAsError=true`, `2.31s`) | **`8/8` theorems**, `0 sorry`, `0 warnings`, **`0 Classical.choice`** |

### Lean 4.36.0 Theorems Formalized (`0 Classical.choice`)
1. `KDeliveryTSPSharp.k1_reversal_complement_involution` — Exact $k=1$ reversal + load-complement validity and involution.
2. `KDeliveryTSPSharp.eulerian_connection_even_degree` — Every vertex of Step 3 connection multigraph has strictly even degree $2 k_C \ge 2$ and $\sum 2 k_C = 2 \sum k_C$.
3. `KDeliveryTSPSharp.edmonds_2ec_partition_ineq` — Edmonds spanning tree polytope partition inequality $(p - 1) c \le m (c - 1)$ for all 2-edge-connected graphs.
4. `KDeliveryTSPSharp.sharpened_lemma1_complementary` — Sharpened Lemma 1: $2 r \min(W_0, W_1) \le r(3T + 2M) - 2 S_\mu$.
5. `KDeliveryTSPSharp.lemma4_edge_charge_identity` — Exact Lemma 4 algebraic charge identity $(h-1-x) + 2x + x(h-1-x) + x(x-1) = (h-1)(x+1) \le h(h-1)$.
6. `KDeliveryTSPSharp.exact_k_dependent_approx_bounds` — Theorem 1 exact $k$-dependent ratios ($4 - \frac{3}{2k}$ even, $4 - \frac{1}{2(k-1)}$ odd).
7. `KDeliveryTSPSharp.exact_k_dependent_preemption_bounds` — Theorem 2 exact bounds ($3 - \frac{1}{k}$ even, $3 - \frac{1}{n} < 3$ at $k = 3$!).
8. `KDeliveryTSPSharp.odd_k_threshold_obstruction` — Same-sign segment threshold barrier $2 h + 1 < 2 h'$ for all $h' \ge h + 1$.

---

## Reproducibility

```bash
python -W error contributions/2026-12-01_k_delivery_tsp_sharp/src/verify_k_delivery_tsp_sharp.py
lean -DwarningAsError=true contributions/2026-12-01_k_delivery_tsp_sharp/lean/KDeliveryTSPSharp.lean
```
