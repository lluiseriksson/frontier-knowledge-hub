# arXiv:2611.35220 — The Location-Dependent Knapsack Problem (LKP / Linear FPTAS & Continuous PTAS)

- **Paper**: *The Location-Dependent Knapsack Problem* (Mauro R. C. da Silva, Lehilton L. C. Pedrosa, Rafael C. S. Schouery, Institute of Computing, University of Campinas, 2026).
- **Problem ($\mathrm{LKP}$)**: Given capacity $L > 0$, items $i \in \{1,\dots,n\}$ with integer values $v_i > 0$, weights $s_i > 0$, and location-dependent multiplier $g_i(h_i)$ where $h_i \ge 0$ is the total weight of preceding items, maximize $\sum_{i \in S} g_i(h_i) v_i$ subject to $\sum_{i \in S} s_i \le L$.

## 1. Core Complexity & Algorithmic Results

1. **Counterexample Separating $\mathrm{LKP}_L$ ($g_i(h) = L - h$) from 0–1 Knapsack (Sec. 2, Table 1)**:
   - Even with unit efficiency $e_i = v_i / s_i = 1$ for all items, optimal $\mathrm{KP}$ packings fail to maximize $\mathrm{LKP}_L$:
     - Capacity $L = 10$, sizes/values $(5, 4, 3, 3, 3, 2)$: $\mathrm{KP}$-optimal subsets $\{5, 3, 2\}$ and $\{4, 3, 3\}$ yield weight $10$ and $\mathrm{LKP}_L$ profits $69$ and $67$, whereas $\{5, 4\}$ (weight $9 < 10$) achieves strictly higher profit $5 \cdot 10 + 4 \cdot 5 = 70$.

2. **Exact Combinatorial Exchange & Reductions (Lem. 1–3, Thm. 1–2)**:
   - **Smith-type efficiency ordering (Lem. 1)**: Adjacent swap $(i, j)$ changes profit by $-s_j v_i + s_i v_j$, so every optimal subset packing sorts selected items by non-increasing $e_i = v_i / s_i$.
   - **Symmetric unit-efficiency closed form (Lem. 2)**: Setting $s_i = v_i = M + a_i$, packing order invariance yields
     $$f(S) = L \sum_{i \in S} s_i - \frac{1}{2}\Bigl(\sum_{i \in S} s_i\Bigr)^2 + \frac{1}{2}\sum_{i \in S} s_i^2,$$
     giving $f(S) = \frac{1}{2}\bigl(rM(M - rM + 2mM + 2A) + 2((1 - r + m)M + A) a(S) - a(S)^2 + a^2(S)\bigr)$ (`M = 8A^2`, `L = mM + A`). Equal-Cardinality Partition reduces cleanly to unit-efficiency $\mathrm{LKP}_L$ (`gap = M + A - A^2/2 > 0`), proving weak NP-hardness.
   - **Strong NP-hardness for two-piece linear $g_j$ (Thm. 2)**: Reducing from $1||\sum \bar{w}_j T_j$ via $g_j(h_j) = \min\{2L - d_j + \bar{p}_j,\; 2L - h_j\} \in [L, 2L]$ makes every optimal solution fill the knapsack and equate $\sum \bar{w}_j g_j(h_j)$ to $\text{const} - \sum \bar{w}_j T_j$.

3. **Approximation Schemes (FPTAS for $\mathrm{LKP}_L$, PTAS for Relatively Continuous $\mathcal{G}$)**:
   - **$\mathrm{LKP}_L$ FPTAS**: Geometric rounding $\operatorname{round}_\varepsilon(x) = (1+\delta)^q$ with $\delta = \varepsilon / n$ gives dynamic-program table $n \times \lceil \log_{1+\delta}(n L V_{\max}) \rceil$.
   - **Relatively Continuous PTAS**: Any non-increasing uniformly continuous $g : [0, L] \to \mathbb{R}_{\ge 1}$ satisfies $g(h + \varepsilon) \ge (1 - \delta) g(h)$ (Thm. 3). Enumerating $|V| \le 2/\varepsilon^2$ heavy/high-profit items (`1/\varepsilon^2` top profits + `1/\varepsilon^2` items of weight `>= \varepsilon^2`), shifting interval breakpoints to multiples of $\varepsilon$ (adjusted length $c'$ keeping $0 \le h'_j - h^*_j < \varepsilon$), and partitioning into at most $1/\varepsilon + 1 \le 2/\varepsilon$ GAP bins preserves profit $\ge (1 - \delta)(f(R^*) - 2\varepsilon f(V^*))$ via $g_{\min}/\varepsilon^2 \le f(V^*)$.
