# Sweep #5630 — A Hybrid Vision Framework for Autonomous Driving in the FIRA Urban Challenge: Constructive Lean 4 Universal Collision-Free Stopping Margin proving faster vision reaction (`dFast < dReact`) within safe obstacle clearance (`dReact + dBrake <= dClear`) strictly enlarges residual safety buffer `dClear - (dReact + dBrake) < dClear - (dFast + dBrake)` (`arXiv:2612.06035`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Walter Iran Amador Valenzuela, Bo Zhou, Meng Cheng Lau ([arXiv:2612.06035](https://arxiv.org/abs/2612.06035))
- **Contribution:** `contributions/2026-12-04_fira-urban-vis-lean` (#5466)
- **Verification:** Python `0/0/0` (`32698462be3413f8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Collision-Free Stopping Margin proving faster vision reaction (`dFast < dReact`) within safe obstacle clearance (`dReact + dBrake <= dClear`) strictly enlarges residual safety buffer `dClear - (dReact + dBrake) < dClear - (dFast + dBrake)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (FIRA Urban Challenge Autonomous Stopping-Distance Clearance Safety) (`0/0/0`):** exact arithmetic audit (`32698462be3413f8`).
