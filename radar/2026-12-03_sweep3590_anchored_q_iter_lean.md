# Sweep #3590 — Model Completed Anchored Q Iteration: Value Iteration on a Learned Local Model for Input Constrained Control: Constructive Lean 4 Universal box-actuator feasibility identity proving every admissible control action `uMin <= u <= uMax` on `Int` has non-negative headroom to both saturation limits whose sum equals exact actuator span `(u - uMin) + (uMax - u) = uMax - uMin` (`arXiv:2612.00448`)

- **Date (UTC):** 2026-12-04T07:17:32Z
- **Original author(s):** Dhruv Singh Kushwaha, Zoleikha Abdollahi Biron ([arXiv:2612.00448](https://arxiv.org/abs/2612.00448))
- **Contribution:** `contributions/2026-12-04_anchored-q-iter-lean` (#3489)
- **Verification:** Python `0/0/0` (`d4d3d462d9c98053`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal box-actuator feasibility identity proving every admissible control action `uMin <= u <= uMax` on `Int` has non-negative headroom to both saturation limits whose sum equals exact actuator span `(u - uMin) + (uMax - u) = uMax - uMin` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Anchored Q-Iteration Input-Constrained Control Box-Margin Identity) (`0/0/0`):** exact arithmetic audit (`d4d3d462d9c98053`).
