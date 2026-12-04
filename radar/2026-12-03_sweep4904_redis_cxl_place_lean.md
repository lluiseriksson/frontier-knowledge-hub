# Sweep #4904 — Where Should Your Keys Live? Metadata-Aware Placement for Redis on CXL Memory: Constructive Lean 4 Universal Tiered-Memory Latency Sandwich proving that for DRAM hits `hDram` and CXL hits `hCxl` (`hDram + hCxl = hTot`) with `lDram <= lCxl`, total access latency satisfies `hTot * lDram <= hDram * lDram + hCxl * lCxl ∧ hDram * lDram + hCxl * lCxl <= hTot * lCxl` (`arXiv:2612.04788`)

- **Date (UTC):** 2026-12-04T18:59:12Z
- **Original author(s):** Duo Zhang, Younghoon Min, Jongryool Kim ([arXiv:2612.04788](https://arxiv.org/abs/2612.04788))
- **Contribution:** `contributions/2026-12-04_redis-cxl-place-lean` (#4758)
- **Verification:** Python `0/0/0` (`db3464026175348f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Tiered-Memory Latency Sandwich proving that for DRAM hits `hDram` and CXL hits `hCxl` (`hDram + hCxl = hTot`) with `lDram <= lCxl`, total access latency satisfies `hTot * lDram <= hDram * lDram + hCxl * lCxl ∧ hDram * lDram + hCxl * lCxl <= hTot * lCxl` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Redis on CXL Tiered DRAM-vs-CXL Weighted Latency Sandwich Bound) (`0/0/0`):** exact arithmetic audit (`db3464026175348f`).
