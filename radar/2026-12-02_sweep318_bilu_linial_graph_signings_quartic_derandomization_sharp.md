# Radar Sweep #318 — Deterministic Bilu–Linial Graph Signings: Quartic Conditional-Expectation Derandomization Below $\sqrt{5(d-1)}$ & $\mathbb{Q}(\sqrt{2})$ Sharp Thresholds (`arXiv:2612.00571`)

- **Date (UTC):** `2026-12-02`
- **Source:** Jonatan Beiruty, *"An improved bound for Bilu–Linial graph signings in deterministic polynomial time"*, [`arXiv:2612.00571`](https://arxiv.org/abs/2612.00571)
- **Opportunity ID:** `OPP-2026-12-02-345`
- **Contribution:** `#299` — [`contributions/2026-12-02_bilu_linial_graph_signings_quartic_derandomization_sharp/`](../contributions/2026-12-02_bilu_linial_graph_signings_quartic_derandomization_sharp/NOTE.md)
- **Status:** **RESOLVED & FORMALLY VERIFIED** (`20/20` Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, zero-float SHA-256 `436366bfefec90db7162f8265f637bcdc84d46d5c31876eeb233c13d1e7fb3f2`)

## Key Findings & Upgrades over `arXiv:2612.00571`

1. **Exact $O(k^2)$ Quartic Conditional-Expectation Sign Rule:** Eliminates Beiruty's Cauchy–Schwarz surrogate $z^2 \le \frac{p}{r^2} c_U^{\mathsf T} A_U^2 c_U$ (saving a factor of $k/2$ in the $z^2$ average and speeding up per-insertion sign selection from $O(k^3)$ to $O(k^2)$), proved in full generality for all $k, M, A$ in Lean 4.36.0 (`quartic_cond_exp_telescoping_bound`).
2. **Strictly Beating $\sqrt{5(d-1)}$ Universally for ALL $d \ge 3$:** Achieves $\|A_s\| < \sqrt{\frac{39}{8}(d-1)} \approx 2.20794\sqrt{d-1}$ for every finite simple graph of max degree $d \ge 3$ (and $\sqrt{\frac{49}{10}(d-1)}$ with $\le 108n$ updates; even Beiruty's original quadratic $C_U$ rule beats $\sqrt{5}$ down to $\sqrt{\frac{99}{20}(d-1)}$).
3. **10x–20x Update-Count Speedup at $r = \sqrt{5(d-1)}$:** Slashes guaranteed nonfinal insertions from $465n$ ($405n$ at $\beta=3$) down to $\le 44n$ (Beiruty's quadratic $C_U$) and **$\le 24n$** (quartic conditional expectation + sharp handshaking $e_K \le \frac{2}{3}(d-1)|K|$).
4. **Exact $\mathbb{Q}(\sqrt{2})$ Sharp Thresholds & Universal $\tau^* = 2 + \sqrt{2}$:**
   - Large-$d$ general graphs: $c_\infty^* = \frac{5 + 4\sqrt{2} + \sqrt{33 + 24\sqrt{2}}}{4} \approx 4.70965$ ($\sqrt{c_\infty^*} \approx 2.17017$), with concrete bounds $c = \frac{24}{5}$ ($d \ge 25$) and $c = \frac{19}{4}$ ($d \ge 200$).
   - Triangle-free graphs (ALL $d \ge 3$): $c_{\mathrm{TF}}^* = \frac{(3+2\sqrt{2})(1+\sqrt{8\sqrt{2}-11})}{2} \approx 4.54646$ ($\sqrt{c_{\mathrm{TF}}^*} \approx 2.13224$), with universal concrete bound $\|A_s\| < \sqrt{\frac{91}{20}(d-1)} \approx 2.13307\sqrt{d-1}$ ($S_{\mathrm{fin}}(d=4) = \frac{272}{273} < 1$).
   - Both sharp limits are attained at the exact same optimal insertion threshold $\tau^* = 2 + \sqrt{2}$.
