# Sweep #5025 — Do dive planners keep their own gradient factors? An audit of four open-source decompression codes with Lean-proved endpoint theorems: Constructive Lean 4 Universal Gradient-Factor Ramp Sandwich proving that along ascent depth `0 <= d <= dFirst` with `gfLo <= gfHi`, the integer-scaled gradient factor `gfScaled d = gfHi * dFirst - (gfHi - gfLo) * d` hits exact endpoints `gfScaled 0 = gfHi * dFirst` and `gfScaled dFirst = gfLo * dFirst`, and stays within `[gfLo * dFirst, gfHi * dFirst]` (`arXiv:2612.05016`)

- **Date (UTC):** 2026-12-04T18:59:58Z
- **Original author(s):** Hiroki Fukui ([arXiv:2612.05016](https://arxiv.org/abs/2612.05016))
- **Contribution:** `contributions/2026-12-04_dive-grad-factor-lean` (#4879)
- **Verification:** Python `0/0/0` (`e132024b5773edd4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Gradient-Factor Ramp Sandwich proving that along ascent depth `0 <= d <= dFirst` with `gfLo <= gfHi`, the integer-scaled gradient factor `gfScaled d = gfHi * dFirst - (gfHi - gfLo) * d` hits exact endpoints `gfScaled 0 = gfHi * dFirst` and `gfScaled dFirst = gfLo * dFirst`, and stays within `[gfLo * dFirst, gfHi * dFirst]` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Dive-Planner Buhlmann Gradient-Factor Linear Endpoint Interpolation Theorem) (`0/0/0`):** exact arithmetic audit (`e132024b5773edd4`).
