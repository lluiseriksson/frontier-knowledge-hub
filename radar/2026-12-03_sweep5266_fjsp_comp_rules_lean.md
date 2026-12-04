# Sweep #5266 — Learning a Unified Policy for Flexible Job-Shop Scheduling With Composable Timing Rules: Constructive Lean 4 Universal Two-Operation Precedence Makespan Lower Bound proving that if operation 2 starts after operation 1 finishes (`s1 + d1 <= s2`) and completes within schedule makespan (`s2 + d2 <= mk`), then `s1 + d1 + d2 <= mk` (`arXiv:2612.05285`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Ziheng Zhang, Wei Zhang, Xin Lou, Hao Zhang ([arXiv:2612.05285](https://arxiv.org/abs/2612.05285))
- **Contribution:** `contributions/2026-12-04_fjsp-comp-rules-lean` (#5102)
- **Verification:** Python `0/0/0` (`6b0a05a5cdd38557`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Two-Operation Precedence Makespan Lower Bound proving that if operation 2 starts after operation 1 finishes (`s1 + d1 <= s2`) and completes within schedule makespan (`s2 + d2 <= mk`), then `s1 + d1 + d2 <= mk` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Flexible Job-Shop Scheduling Composable Precedence-Chain Makespan Bound) (`0/0/0`):** exact arithmetic audit (`6b0a05a5cdd38557`).
