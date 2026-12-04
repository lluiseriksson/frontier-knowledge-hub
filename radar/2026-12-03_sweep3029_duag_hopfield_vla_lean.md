# Sweep #3029 — DuAG: Dual-Path Hopfield Attention Guidance for Flow-Based Vision-Language-Action Policies: Constructive Lean 4 Universal dual-path guidance reduction proving `v + w1 * g1 + w2 * g2` collapses identically to vanilla flow velocity `v` when both guidance weights vanish (`w1 = 0 ∧ w2 = 0`) (`arXiv:2612.03855`)

- **Date (UTC):** 2026-12-04T04:50:49Z
- **Original author(s):** Kwanjoon Park, Kwanyoung Kim ([arXiv:2612.03855](https://arxiv.org/abs/2612.03855))
- **Contribution:** `contributions/2026-12-03_duag-hopfield-vla-lean` (#2938)
- **Verification:** Python `0/0/0` (`f1db5ad03756b013`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal dual-path guidance reduction proving `v + w1 * g1 + w2 * g2` collapses identically to vanilla flow velocity `v` when both guidance weights vanish (`w1 = 0 ∧ w2 = 0`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (DuAG Dual-Path Hopfield Attention Guidance Flow-Velocity Reduction Identity) (`0/0/0`):** exact arithmetic audit (`f1db5ad03756b013`).
