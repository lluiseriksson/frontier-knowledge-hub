# Sweep #7501 — Controlling truncation errors in loop tensor network renormalization: Constructive Lean 4 Universal Loop-TNR SVD Split proving total squared singular-value spectrum weight `wTot` partitioned into bond-dimension-retained weight `wKeep` and controlled truncated tail `1 <= wTr` (`wKeep + wTr = wTot`) satisfies `wKeep < wTot` and `wTot - wKeep = wTr`. (`arXiv:2611.33807`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Rikuto Fushio, Kokin Cho, Yuta Yamamoto et al. ([arXiv:2611.33807](https://arxiv.org/abs/2611.33807))
- **Contribution:** `contributions/2026-12-04_loop-tnr-trunc-lean` (#7233)
- **Verification:** Python `0/0/0` (`c61fa3abf0026619`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Loop-TNR SVD Split proving total squared singular-value spectrum weight `wTot` partitioned into bond-dimension-retained weight `wKeep` and controlled truncated tail `1 <= wTr` (`wKeep + wTr = wTot`) satisfies `wKeep < wTot` and `wTot - wKeep = wTr`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Loop-TNR Singular-Value Retained-Weight vs Truncation-Error Conservation) (`0/0/0`):** exact arithmetic audit (`c61fa3abf0026619`).
