# Frontier Sweep #83 — Dual-Server Domination in Graphs (`arXiv:2611.41548`)

- **Date:** 2026-12-01
- **Source:** *"Complexity and algorithms for dual-server domination in graphs"* ([`arXiv:2611.41548`](https://arxiv.org/abs/2611.41548))
- **Opportunity ID:** `OPP-2026-12-01-103`
- **Contribution #95:** [`contributions/2026-12-01_dual-server-interval-collapse-turan-extremal-and-p4sparse-gap/NOTE.md`](../contributions/2026-12-01_dual-server-interval-collapse-turan-extremal-and-p4sparse-gap/NOTE.md)

## Key Unconditional Breakthroughs
1. **Universal Interval-Graph Collapse (Theorem 1 — Strictly Generalizing `Theorem thm:pig`):** Proves constructively via **Top-Level Alternating + Unique-Parent Inversion** 2-coloring that **every** $2$-dominating set of **every** interval graph $G$ (arbitrary nesting & duplicates — no properness required!) is a dual-server dominating set, so $\gamma_{ds}(G) = \gamma_2(G)$ for **all** interval graphs (putting \textsc{DualServer} in P on all interval graphs, razor-sharp against proper circular-arc $C_6$ and split/undirected-path $S_3$!). Formalized universally for arbitrary finite interval families in Lean 4!
2. **Exact Zero-Gap Mantel–Turán Extremal Bound (Theorem 2):** Proves $\gamma_{ds}(G) \le k + \lfloor (n - k) \cdot \lfloor(k-1)^2/4\rfloor / \binom{k}{2} \rfloor$ for EVERY graph $G$ of order $n$ with $\gamma_2(G) = k \ge 2$, AND exact zero-gap tightness for all $k \ge 3, m \ge 1$ on BOTH 2-degenerate bipartite and split/chordal $G_{k, m}$ via the exact Mantel–Turán cancellation $\lfloor k^2/4\rfloor - \lfloor(k-t)^2/4\rfloor \ge t$ ($k \ge 4$). Yields $\gamma_{ds} = \gamma_2$ for all $\gamma_2 \le 2$ and all $n \le 5$, plus $\gamma_{ds}/\gamma_2 = \Theta(n)$ and $\gamma_{ds}/n \to \frac{1}{2}^-$.
3. **Complete Exhaustive 6-Vertex Classification (Theorem 3):** Exhaustive audit over all $1{,}096$ labeled graphs on $n \le 5$ ($0$ gap graphs) and all $32{,}768$ labeled graphs on $n = 6$ proves **exactly 5 isomorphism classes** ($1{,}080$ labeled graphs), all with $(\gamma_2, \gamma_{ds}) = (3, 4)$: $C_6$, $C_6 + e_{\mathrm{core}}$, $C_6 + P_3$, $K_3 \square K_2 - e$, and the 3-sun $S_3$ (beating the paper's 8-vertex $P_4$-sparse example $2K_2 + 2K_2$).
4. **Universal Connected $P_4$-Sparse Gap-1 Rigidity (Theorem 4):** Proves $\gamma_{ds}(G) - \gamma_2(G) \in \{0, 1\}$ for **every** connected $P_4$-sparse graph $G$ (thin spiders always have gap $0$; thick spiders have gap $1$; general joins and apex joins $K_1 + H$ always have gap $\le 1$).

## Verification
- **Exact Python (zero floats):** `verify_dual_server_interval_turan.py` → `OVERALL: ALL PASS` (SHA-256 `4ff33b045bed7bd4...`).
- **Lean 4.36.0 (`-DwarningAsError=true`, zero imports):** `DualServerIntervalTuran.lean` → `10/10` theorems (including full universal interval-graph proof `interval_top_level_alternating_theorem`!), `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `EXIT 0` (`3.24s`).
