# Sweep #4985 — Delay-Robust Tracking Control of Quadruped Robots via Adaptive Error Bounds: Constructive Lean 4 Universal Delay-Tracking Error Envelope proving that reducing actuator delay `tau' <= tau` under bounded velocity `vMax` and base tracking error `e0` (`e0 + tau * vMax <= eLim`) preserves safety envelope `e0 + tau' * vMax <= eLim` (`arXiv:2612.04944`)

- **Date (UTC):** 2026-12-04T18:59:45Z
- **Original author(s):** Gerardo Flores ([arXiv:2612.04944](https://arxiv.org/abs/2612.04944))
- **Contribution:** `contributions/2026-12-04_delay-rob-quad-lean` (#4839)
- **Verification:** Python `0/0/0` (`de794d0747ffbb78`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Delay-Tracking Error Envelope proving that reducing actuator delay `tau' <= tau` under bounded velocity `vMax` and base tracking error `e0` (`e0 + tau * vMax <= eLim`) preserves safety envelope `e0 + tau' * vMax <= eLim` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Delay-Robust Quadruped Tracking Adaptive Error-Envelope Bound) (`0/0/0`):** exact arithmetic audit (`de794d0747ffbb78`).
