# Sweep #4937 — MOTSR: Learning Multi-Order Temporal Dynamics with Spatial Residuals for Generalizable AI-Generated Video Detection: Constructive Lean 4 Universal Second-Order Temporal Difference Telescoping proving that for any 4 consecutive integer frame features `x0, x1, x2, x3`, the sum of second-order differences `((x2 - x1) - (x1 - x0)) + ((x3 - x2) - (x2 - x1))` equals endpoint velocity jump `(x3 - x2) - (x1 - x0)` (`arXiv:2612.04851`)

- **Date (UTC):** 2026-12-04T18:59:24Z
- **Original author(s):** Hang Wang, Chao Shen ([arXiv:2612.04851](https://arxiv.org/abs/2612.04851))
- **Contribution:** `contributions/2026-12-04_motsr-vid-det-lean` (#4791)
- **Verification:** Python `0/0/0` (`8567a8c01e3a3132`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Second-Order Temporal Difference Telescoping proving that for any 4 consecutive integer frame features `x0, x1, x2, x3`, the sum of second-order differences `((x2 - x1) - (x1 - x0)) + ((x3 - x2) - (x2 - x1))` equals endpoint velocity jump `(x3 - x2) - (x1 - x0)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (MOTSR Multi-Order Temporal Difference Telescoping Identity) (`0/0/0`):** exact arithmetic audit (`8567a8c01e3a3132`).
