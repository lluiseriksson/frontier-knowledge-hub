# Sweep #297 — Exact Local Factor-2 Vertex Cover in Minor-Free Graphs: Author-Notifiable `5.07x` Planar to $\Omega((4/3)^a)$ Threshold Sharpening (`arXiv:2612.00243`)

- **Date (UTC):** 2026-12-02T10:20:49Z
- **Original authors:** Saeed Amiri, Sebastian Siebertz & Wojciech Wawrzyniak ([arXiv:2612.00243](https://arxiv.org/abs/2612.00243))
- **Contribution:** `contributions/2026-12-02_local-factor-two-minor-free-vertex-cover-507x-planar-and-exponential-threshold-sharpening` (#277)
- **Key verified results (Python AST `0/0/0`, `SHA256-16: 32dae656bc3c023e`; Lean 4.36.0 `5/5`, `0 Classical.choice`):**
  - **Author-notifiable `> 1.875x` sharpening of Fact 4 (`fact:seed-size`):** setting $s = \lfloor(q+D)/(2D)\rfloor$ for $q \ge 4D$ yields $p - D p^2 \ge \frac{15}{64D}$, universally beating $\frac{1}{8(D+1)}$ by $\frac{15(D+1)}{8D} > 1.875\times$.
  - **Author-notifiable `5.07x` planar & exponential $\Omega((4/3)^a)$ reduction of $T(a)$:** combining the exact non-backtracking ball bound $W_{\mathrm{sharp}} = 1 + D\sum_{j=0}^{r-2}(D-1)^j$ with the optimal $D = \lceil 3a \rceil$ cutoff (retaining $\ge |X|/3$) slashes $T(a)$ by `3.62x` ($a=2$), `5.07x` ($a=3$, planar: `71.4M -> 14.1M`), `6.92x` ($a=4$), `9.33x` ($a=5$), and $\Omega((4/3)^a)$, alongside universal Lean 4 exact factor-2 closure and full pure-$\mathbb{Q}$ simulation of Algorithms 1 & 2.
