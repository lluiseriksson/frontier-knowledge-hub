# Sweep #5548 — HAFAR: Hallucination-Aware Filtering and Augmentation Refinement for LLM-Augmented Recommender Systems: Constructive Lean 4 Universal Hallucination-Pruning Precision Gain proving filtering `1 <= kDrop <= nHall` hallucinated items while retaining `1 <= nRel` relevant items strictly lifts recommendation precision in cross-multiplied exact form `nRel * (nRel + (nHall - kDrop)) < nRel * (nRel + nHall)` (`arXiv:2612.05834`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Faisal Baber, Dmitry I. Ignatov, Majid Sohrabi ([arXiv:2612.05834](https://arxiv.org/abs/2612.05834))
- **Contribution:** `contributions/2026-12-04_hafar-rec-sys-lean` (#5384)
- **Verification:** Python `0/0/0` (`74c7e32047cba93d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Hallucination-Pruning Precision Gain proving filtering `1 <= kDrop <= nHall` hallucinated items while retaining `1 <= nRel` relevant items strictly lifts recommendation precision in cross-multiplied exact form `nRel * (nRel + (nHall - kDrop)) < nRel * (nRel + nHall)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (HAFAR Hallucination-Aware Filtering Recommender Precision Lift) (`0/0/0`):** exact arithmetic audit (`74c7e32047cba93d`).
