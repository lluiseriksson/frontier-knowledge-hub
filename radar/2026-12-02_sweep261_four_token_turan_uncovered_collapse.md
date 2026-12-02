# Radar Sweep #261 — Unconditional Zero-Uncovered-Pair Collapse ($m \ge 21$) & Sharp $(1 - 1/\sqrt{2})m$ Support Bound for Minimum $(m,4,3)$-Turán Families and $F_4(K_{2,m})$

- **Date:** 2026-12-02
- **Source:** Vaibhav Suvagiya, [`arXiv:2612.00048`](https://arxiv.org/abs/2612.00048) (*"An unconditional upper bound for domination in the four-token graph of $K_{2,m}$"*, Dec 2026)
- **Opportunity ID:** `OPP-2026-12-02-286` (Status: **CLOSED — FULLY VERIFIED & LEAN-FORMALIZED**)
- **Contribution:** `#240` — [`contributions/2026-12-02_four_token_turan_uncovered_collapse/`](../contributions/2026-12-02_four_token_turan_uncovered_collapse/NOTE.md)

## Key Finding

Suvagiya (`arXiv:2612.00048`) proved Lemma 1 ($d(u) - d(v) \le m - 3$) and Lemma 2 (the uncovered pairs of any minimum $(m,4,3)$-Turán family use at most $\lceil m/2 \rceil$ vertices for $m \ge 6$) to deduce $\gamma(F_4(K_{2,m})) \le T(m,4,3) + \lfloor(m-1)^2/4\rfloor$ for $m \ge 6$.

We discovered and formally verified three strict upgrades:
1. **Universal Edge-Saving Clone-Exchange Lemma:** Whenever $d(v) > d(u, v)$, omitting **both** endpoints of an edge $\{a, b\} \in G_v([m] \setminus \{u, v\})$ sharpens Lemma 1 to $d(u) - d(v) \le (m - 4) - d(u, v)$.
2. **Unconditional Zero-Uncovered-Pair Collapse for ALL $m \ge 21$:** Combining the edge-saving exchange with $d(x, z) + d(y, z) \ge m - 3$ and the excluded-pair average $(m-2)d(z^*) + d(x) + d(y) \le 3\,\mathrm{Tur}_3(m)$ produces three strictly positive shifted cubics in $u = \lfloor m/3 \rfloor - 7 \ge 0$ (`3u^3+36u^2+111u+22`, `3u^3+39u^2+132u+36`, `3u^3+42u^2+159u+84`), proving **ZERO** uncovered pairs exist in ANY minimum $(m,4,3)$-Turán family for ALL $m \ge 21$.
3. **Sharp $(1 - 1/\sqrt{2})m$ Star-Support Bound & Extension to $m = 5$:** Proves $2a(a-1) \ge m^2 - 7m + 14$ for all $m \ge 5$, extending Theorem 1 down to $m = 5$ ($\gamma(F_4(K_{2,5})) \le 7$ on $35$ vertices, sharp $m = 4$ boundary) and strictly beating $\lceil m/2 \rceil$ for all $m \ge 9$.

## Artifacts & Verification
- Exact zero-float Python verifier: `contributions/2026-12-02_four_token_turan_uncovered_collapse/src/verify_four_token_turan_uncovered_collapse.py` (`OVERALL: ALL PASS`, SHA-256 `29ccbd0108a6858c2f850f539c0078e6ef442d71e627ea9b99e13700d3d898a5`).
- Zero-dependency Lean 4.36.0 proof: `contributions/2026-12-02_four_token_turan_uncovered_collapse/lean/FourTokenTuranUncoveredCollapse.lean` (`18/18` theorems, `LEAN_EXIT=0`, `0 sorry`, `0 warnings`, **`0 Classical.choice`**, `3/18` zero-axiom theorems, `10.44s`).
