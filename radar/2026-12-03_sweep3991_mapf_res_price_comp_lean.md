# Sweep #3991 — Adaptive Resource Pricing for Multi-Agent Path Finding via Space-Time Resource Competition: Constructive Lean 4 Universal congestion-pricing monotonicity proving raising space-time unit price (`pLow < pHigh`) on any path traversing `1 <= k` contended cells strictly increases penalized path cost (`c0 + k * pLow < c0 + k * pHigh`) (`arXiv:2612.01756`)

- **Date (UTC):** 2026-12-04T09:44:50Z
- **Original author(s):** Yuxuan Wang, Zhouxing Su, Mao Luo, Ye Gao, Zhipeng Lv ([arXiv:2612.01756](https://arxiv.org/abs/2612.01756))
- **Contribution:** `contributions/2026-12-04_mapf-res-price-comp-lean` (#3891)
- **Verification:** Python `0/0/0` (`cde5c7a3b325491d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal congestion-pricing monotonicity proving raising space-time unit price (`pLow < pHigh`) on any path traversing `1 <= k` contended cells strictly increases penalized path cost (`c0 + k * pLow < c0 + k * pHigh`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (MAPF Space-Time Adaptive Resource-Pricing Penalty Monotonicity) (`0/0/0`):** exact arithmetic audit (`cde5c7a3b325491d`).
