# Sweep #5105 — Extending GPU Databases with Semantic Queries over Multimodal Data: Constructive Lean 4 Universal Relational-Pushdown Semantic Savings proving filtering out `nFilt >= 1` rows before invoking an expensive multimodal GPU semantic operator (`nKept + nFilt = nRows`, `1 <= cSem`) strictly reduces operator cost `nKept * cSem < nRows * cSem` (`arXiv:2612.05153`)

- **Date (UTC):** 2026-12-04T19:00:22Z
- **Original author(s):** Rathijit Sen, Matteo Interlandi ([arXiv:2612.05153](https://arxiv.org/abs/2612.05153))
- **Contribution:** `contributions/2026-12-04_gpu-db-sem-mm-lean` (#4959)
- **Verification:** Python `0/0/0` (`78cfb9d15799349e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Relational-Pushdown Semantic Savings proving filtering out `nFilt >= 1` rows before invoking an expensive multimodal GPU semantic operator (`nKept + nFilt = nRows`, `1 <= cSem`) strictly reduces operator cost `nKept * cSem < nRows * cSem` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (GPU Multimodal Semantic Database Predicate-Pushdown Inference Savings) (`0/0/0`):** exact arithmetic audit (`78cfb9d15799349e`).
