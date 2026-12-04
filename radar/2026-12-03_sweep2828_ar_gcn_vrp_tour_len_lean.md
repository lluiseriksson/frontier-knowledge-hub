# Sweep #2828 — Revisiting Autoregressive GCNs for Vehicle Routing Problems: Constructive Lean 4 Universal VRP route-edge additivity proving serving `n` customer stops across `k >= 1` depot-anchored routes uses exactly `n + k` directed tour edges, strictly exceeding single-tour length `n + 1` whenever `k >= 2` (`arXiv:2612.02972`)

- **Date (UTC):** 2026-12-04T02:34:55Z
- **Original author(s):** Zhipeng Zhong, Junquan Huang, Yu Huang, Boyuan Zheng, Jungang Li, Zihao Dongfang ([arXiv:2612.02972](https://arxiv.org/abs/2612.02972))
- **Contribution:** `contributions/2026-12-03_ar-gcn-vrp-tour-len-lean` (#2753)
- **Verification:** Python `0/0/0` (`3ae2d7ef6c94b576`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal VRP route-edge additivity proving serving `n` customer stops across `k >= 1` depot-anchored routes uses exactly `n + k` directed tour edges, strictly exceeding single-tour length `n + 1` whenever `k >= 2` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Autoregressive-GCN Vehicle Routing Multi-Route Edge-Count Conservation) (`0/0/0`):** exact arithmetic audit (`3ae2d7ef6c94b576`).
