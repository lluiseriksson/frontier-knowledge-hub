# Sweep #3874 — FoundationFlow: Simple, Direct, and Zero-Shot Scene Flow Estimation: Constructive Lean 4 Universal rigid/pointwise scene-flow cycle identity proving forward displacement `p1 - p0` reconstructs target position `p0 + (p1 - p0) = p1` and cancels backward displacement `(p1 - p0) + (p0 - p1) = 0` on `Int` (`arXiv:2612.02196`)

- **Date (UTC):** 2026-12-04T09:44:23Z
- **Original author(s):** Tianwei Shen, Aleksandr Efitorov, Zixi Liu, Daniel Zou, Soha Pouya, Stan Birchfield ([arXiv:2612.02196](https://arxiv.org/abs/2612.02196))
- **Contribution:** `contributions/2026-12-04_foundationflow-3d-lean` (#3774)
- **Verification:** Python `0/0/0` (`0f85325ca262366a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal rigid/pointwise scene-flow cycle identity proving forward displacement `p1 - p0` reconstructs target position `p0 + (p1 - p0) = p1` and cancels backward displacement `(p1 - p0) + (p0 - p1) = 0` on `Int` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (FoundationFlow 3D Scene-Flow Forward-Backward Cycle-Consistency Identity) (`0/0/0`):** exact arithmetic audit (`0f85325ca262366a`).
