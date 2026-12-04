# Sweep #5251 — SemMV: Materialized Views for Semantic Query Processing over Evolving Data: Constructive Lean 4 Universal Incremental-View Maintenance Savings proving reusing `nCache >= 1` unchanged materialized semantic rows (`nDelta + nCache = nTot`) strictly cuts per-update LLM invocation cost `nDelta * cLlm < nTot * cLlm` for `cLlm >= 1` (`arXiv:2612.05260`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Wanting Li (1), Hengze Lu (1), Zixin Wei (1), Shanghao Liu (1), Yongjun He (2), Wenqi Jiang (1) ((1) National University of Singapore, (2) ETH Zurich) ([arXiv:2612.05260](https://arxiv.org/abs/2612.05260))
- **Contribution:** `contributions/2026-12-04_semmv-mat-view-lean` (#5087)
- **Verification:** Python `0/0/0` (`c1ac6fcd6e4eb2e8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Incremental-View Maintenance Savings proving reusing `nCache >= 1` unchanged materialized semantic rows (`nDelta + nCache = nTot`) strictly cuts per-update LLM invocation cost `nDelta * cLlm < nTot * cLlm` for `cLlm >= 1` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SemMV Materialized Semantic-View Incremental-Maintenance Speedup Bound) (`0/0/0`):** exact arithmetic audit (`c1ac6fcd6e4eb2e8`).
