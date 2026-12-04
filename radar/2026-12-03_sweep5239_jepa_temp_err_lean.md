# Sweep #5239 — Localizing Temporal Errors in AI-Generated Videos via JEPA Predictive Inconsistency: Constructive Lean 4 Universal Temporal-Consistency Partition proving generated video frames `fTot` partitioned into predictively consistent frames `fCons` and localized temporal-error frames `fErr` (`fCons + fErr = fTot`) satisfy `fCons <= fTot ∧ fTot - fCons = fErr` (`arXiv:2612.05238`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Zhaoyuan Zhang, Minshan Xie, Tien-Tsin Wong ([arXiv:2612.05238](https://arxiv.org/abs/2612.05238))
- **Contribution:** `contributions/2026-12-04_jepa-temp-err-lean` (#5075)
- **Verification:** Python `0/0/0` (`a7c5cc775d5b57bd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Temporal-Consistency Partition proving generated video frames `fTot` partitioned into predictively consistent frames `fCons` and localized temporal-error frames `fErr` (`fCons + fErr = fTot`) satisfy `fCons <= fTot ∧ fTot - fCons = fErr` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (JEPA Video Predictive-Inconsistency Temporal-Error Frame Conservation) (`0/0/0`):** exact arithmetic audit (`a7c5cc775d5b57bd`).
