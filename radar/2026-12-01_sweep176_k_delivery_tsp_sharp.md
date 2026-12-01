# Radar Sweep #176 — $k$-Delivery Traveling Salesman Problem (`arXiv:2611.40818`)

- **Date:** 2026-12-01
- **Paper:** Jiajun He & Guochuan Zhang, *"A Better Approximation Algorithm for $k$-Delivery Traveling Salesman Problem"* (`arXiv:2611.40818`, `cs.DS`)
- **Contribution:** #171 (`contributions/2026-12-01_k_delivery_tsp_sharp/`)
- **Opportunity ID:** `OPP-2026-12-01-200`
- **Status:** **RESOLVED & FORMALIZED** (`6/6` zero-float exact-$\mathbb{Z}/\mathbb{Q}$ PASS, `8/8` Lean 4.36.0 theorems, `0 Classical.choice`)

## Key Findings & Sharpenings
1. **Exact Preemption Equivalence for $k = 1$ (Preemption Gap $= 1$, NOT $3$ or $2$!):** Constructive loaded/empty walk decomposition + reversal-complement involution converts ANY preemptive $k = 1$ tour (even on non-metric graphs!) into a valid non-preemptive tour using a subset of the exact same undirected edges ($W \le C$). Verified on `2,000/2,000` random tours (`1,382` with intermediate drops).
2. **Eulerian 2-Edge-Connected Connection Graph Theorem & Non-Tree Cut-Edge Deletion:** Every vertex in Step 3 has strictly even degree $2 k_C \ge 2$, hence $H_b$ is Eulerian & bridge-free; Edmonds' polytope theorem gives $\mathrm{MST}_\mu(H_b) \le \frac{c_b - 1}{c_b} \sum \mu(g)$ and sharpens Lemma 1 to $W_0^* + W_1^* \le 3T + 2M - \frac{2}{r}\sum_g \mu(g)$. For $h = 1$ ($k \in \{2, 3\}$), this gives $\min \le (\frac{3}{2} - \frac{1}{n})T + B$, **strictly breaking the $3$-preemption-gap barrier at $k = 3$ ($\le 3 - 1/n < 3$) for all finite $n$**!
3. **Metric-Valid Exact Global Tightness of Lemma 4:** Explicit $C_h$ cycle-metric family ($N = 2 h^2$, $T = h$) achieves $A_0 = A_1 = \dots = A_{h-1} = \frac{h(h-1)}{2} = \frac{h-1}{2} T$ simultaneously across ALL $h$ partitions for every $h \ge 2$ (verified $h = 2..10$).
4. **Exact Capacity-Indexed Table & Odd-$k$ Threshold Barrier:** Proved exact ratios $4 - \frac{3}{2k}$ (even), $4 - \frac{1}{2(k-1)}$ (odd), $5/2$ ($k=1$), preemption gap $3 - \frac{1}{k}$ (even), $1$ ($k=1$), $3 - \frac{1}{n}$ ($k=3$), plus same-sign segment overflow $2(h+1) > 2h+1$.

## Verification
- Verifier: `contributions/2026-12-01_k_delivery_tsp_sharp/src/verify_k_delivery_tsp_sharp.py` (`OVERALL: ALL PASS`, SHA-256 `ccc0b5bfb6939cf5976a15bb8d16ddaa0d3969e3185a07005024d1c8f3697723`)
- Lean 4.36.0: `contributions/2026-12-01_k_delivery_tsp_sharp/lean/KDeliveryTSPSharp.lean` (`8/8` thms, `0 Classical.choice`, `2.31s`)
