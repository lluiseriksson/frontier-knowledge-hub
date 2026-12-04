# Sweep #3069 — Looked Up, Not Reconstructed: Vision-Language Models Retrieve Each Box Coordinate at Its Own Decoding Steps: Constructive Lean 4 Universal decoded-box positivity theorem proving strictly ordered corner coordinates `x1 < x2` and `y1 < y2` guarantee strictly positive bounding-box area `1 <= (x2 - x1) * (y2 - y1)` (`arXiv:2612.03683`)

- **Date (UTC):** 2026-12-04T04:50:56Z
- **Original author(s):** Bo Zeng, Chris Biemann, Xintong Wang ([arXiv:2612.03683](https://arxiv.org/abs/2612.03683))
- **Contribution:** `contributions/2026-12-03_vlm-box-4coord-dec-lean` (#2978)
- **Verification:** Python `0/0/0` (`199f1a1ca0744bc2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal decoded-box positivity theorem proving strictly ordered corner coordinates `x1 < x2` and `y1 < y2` guarantee strictly positive bounding-box area `1 <= (x2 - x1) * (y2 - y1)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (VLM Coordinate-Step Bounding-Box Positive-Area Non-Degeneracy Bound) (`0/0/0`):** exact arithmetic audit (`199f1a1ca0744bc2`).
