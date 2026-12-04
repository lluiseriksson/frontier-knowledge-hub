# Sweep #4039 — Few Anomaly Labels Are Better Spent on Training Than on Detector Selection: Constructive Lean 4 Universal label-budget conservation proving shifting `d <= nSel` scarce anomaly labels from detector selection into model training preserves total annotation budget (`(nTrain + d) + (nSel - d) = nTrain + nSel`) (`arXiv:2612.01629`)

- **Date (UTC):** 2026-12-04T09:45:01Z
- **Original author(s):** Alexander Apartsin, Yehudit Aperstein ([arXiv:2612.01629](https://arxiv.org/abs/2612.01629))
- **Contribution:** `contributions/2026-12-04_anom-label-alloc-lean` (#3939)
- **Verification:** Python `0/0/0` (`c69b4d33342e1763`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal label-budget conservation proving shifting `d <= nSel` scarce anomaly labels from detector selection into model training preserves total annotation budget (`(nTrain + d) + (nSel - d) = nTrain + nSel`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Anomaly-Label Budget Reallocation Conservation) (`0/0/0`):** exact arithmetic audit (`c69b4d33342e1763`).
