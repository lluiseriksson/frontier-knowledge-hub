# Sweep #3583 — DELTA: Dual-Delay Early-and-Late Tap Allocation for Pipelined LMS Adaptive Filters: Constructive Lean 4 Universal dual-delay tap-partition identity proving partitioning an `nTot`-tap adaptive filter into early (`nEarly`) and late (`nLate`) pipelined banks (`nEarly + nLate = nTot`) uniquely determines `nLate = nTot - nEarly` (`arXiv:2612.00490`)

- **Date (UTC):** 2026-12-04T07:17:30Z
- **Original author(s):** Mohd Tasleem Khan ([arXiv:2612.00490](https://arxiv.org/abs/2612.00490))
- **Contribution:** `contributions/2026-12-04_delta-pipe-lms-lean` (#3482)
- **Verification:** Python `0/0/0` (`7693a0e32bf07bb9`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal dual-delay tap-partition identity proving partitioning an `nTot`-tap adaptive filter into early (`nEarly`) and late (`nLate`) pipelined banks (`nEarly + nLate = nTot`) uniquely determines `nLate = nTot - nEarly` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (DELTA Pipelined-LMS Dual-Delay Early-and-Late Tap Conservation) (`0/0/0`):** exact arithmetic audit (`7693a0e32bf07bb9`).
