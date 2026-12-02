# Radar Sweep #325 — 2-Weakly Compatible Split Systems: Exact $f(m)=2m-2$, Sharp $M_1(n) \le n^2-3n+3$, $2\times$ Lower Bound $(n-1)^2$, and $4.6\times$ Exponent Constant Reduction (`arXiv:2612.01710`)

- **Date (UTC):** `2026-12-02`
- **Source:** Pei Wu, *"A Near-Quadratic Upper Bound for 2-Weakly Compatible Split Systems"*, [`arXiv:2612.01710`](https://arxiv.org/abs/2612.01710)
- **Opportunity ID:** `OPP-2026-12-02-352`
- **Contribution:** `#306` — [`contributions/2026-12-02_two_weakly_compatible_splits_sharp_bounds_and_constructions/`](../contributions/2026-12-02_two_weakly_compatible_splits_sharp_bounds_and_constructions/NOTE.md)
- **Status:** **RESOLVED & FORMALLY VERIFIED** (`20/20` Lean 4.36.0 theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, SHA-256 `c783a10a82560e8d0307272110309712e5c7706154149baf5a311b947910d02b`)

## Key Findings & Upgrades over `arXiv:2612.01710`

1. **Exact $f(m) = 2m - 2$ for ALL $m \ge 3$:** Sharpens Proposition A.4 (using $\varnothing \mid Z \notin \mathcal{U}$ so $|\mathcal{U}| \ge 3$ already forces compatibility/linearity and $|\partial_{x'} \mathcal{T}| \le 2$) and matches $2m - 2$ via the explicit doubled-chain construction (replacing Wu's $3m - 5$).
2. **Exact $M_1(5) = 13$ & Sharp $M_1(n) \le n^2 - 3n + 3 < n^2$ ($C = 1$ vs Wu's $C = 2$ and $\frac{3}{2}n^2$):** Cuts the $F_1$-free leading constant by $33\%$ and $C$ in half.
3. **$2\times$ Lower Bound $M(n) \ge (n - 1)^2$ ($\forall n \ge 6$), Exact $M(6) = 28$, & 3-Partite Latin-Square Family (`73` Splits on `[9]`):** Doubles Wu's circular bound $\binom{n}{2}$ via size-$\le 2$ inertness + circular size-$\ge 3$, and proves 3-uniform $F_2$-freeness $\iff$ (codegree $\le 3 \land K_4^{(3)}$-free).
4. **$4.6\times$ Exponent Sharpening in Theorem 1 ($B_{\mathrm{Wu}} = \frac{2}{\log(20/19)} \approx 38.99 \longrightarrow B^* = \frac{1}{\log(9/8)} \approx 8.49 < 9$):** Combines $12\times$ tighter sampling ($m = \lceil 4\rho^{-1}\log K \rceil$, $C = 1$), optimal contraction exponent $\theta = 8/9 + \varepsilon$ (vs $19/20$), and exact Step-4 arithmetic-sum factor-2 recovery.
