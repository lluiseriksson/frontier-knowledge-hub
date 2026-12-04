# Sweep #4912 — Cancellation Is Not Reclamation: Cleanup Ownership and Resource Accounting in Software-Agent Evaluation: Constructive Lean 4 Universal Cleanup-Leak Accounting Identity proving that cancelled tasks `nCanc` split into reclaimed `nRecl` and leaked `nLeak` (`nRecl + nLeak = nCanc`) strictly satisfy `nRecl < nCanc` whenever `1 <= nLeak`, and `nLeak = nCanc - nRecl` (`arXiv:2612.04803`)

- **Date (UTC):** 2026-12-04T18:59:15Z
- **Original author(s):** You Liu, Quanchao Lu ([arXiv:2612.04803](https://arxiv.org/abs/2612.04803))
- **Contribution:** `contributions/2026-12-04_cancel-reclaim-agt-lean` (#4766)
- **Verification:** Python `0/0/0` (`8efb34c6646843d7`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Cleanup-Leak Accounting Identity proving that cancelled tasks `nCanc` split into reclaimed `nRecl` and leaked `nLeak` (`nRecl + nLeak = nCanc`) strictly satisfy `nRecl < nCanc` whenever `1 <= nLeak`, and `nLeak = nCanc - nRecl` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Agent-Evaluation Cancellation vs Reclamation Resource-Leak Accounting) (`0/0/0`):** exact arithmetic audit (`8efb34c6646843d7`).
