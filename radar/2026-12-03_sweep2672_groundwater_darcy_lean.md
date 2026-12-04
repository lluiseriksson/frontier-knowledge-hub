# Sweep #2672 — Stepwise Benchmarking on Real-World, Data-Scarce Groundwater Problems: Constructive Lean 4 Universal Darcy-flux monotonicity proving higher hydraulic conductivity (`k1 <= k2`) and steeper head drop (`dh1 <= dh2`) yield `>=` Darcy discharge (`k1 * dh1 <= k2 * dh2`) (`arXiv:2612.04178`)

- **Date (UTC):** 2026-12-04T02:34:28Z
- **Original author(s):** Julia Pelzer, Serge Kotchourko, Amin Totounferoush, Miriam Schulte ([arXiv:2612.04178](https://arxiv.org/abs/2612.04178))
- **Contribution:** `contributions/2026-12-03_groundwater-darcy-lean` (#2597)
- **Verification:** Python `0/0/0` (`b7b1820bc0360aaf`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Darcy-flux monotonicity proving higher hydraulic conductivity (`k1 <= k2`) and steeper head drop (`dh1 <= dh2`) yield `>=` Darcy discharge (`k1 * dh1 <= k2 * dh2`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Groundwater Darcy Flux Permeability and Head-Gradient Monotonicity) (`0/0/0`):** exact arithmetic audit (`b7b1820bc0360aaf`).
