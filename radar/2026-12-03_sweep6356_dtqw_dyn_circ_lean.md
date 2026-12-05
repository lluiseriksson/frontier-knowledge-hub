# Sweep #6356 — Realization of Discrete-Time Quantum Walks via Dynamic Circuits: Constructive Lean 4 Universal 1D DTQW Light-Cone Cardinality proving after `1 <= tStep` coin-shift steps from the origin, reachable lattice positions `[-tStep, +tStep]` have odd cardinality `(2 * tStep + 1) % 2 = 1` strictly exceeding `tStep` (`tStep < 2 * tStep + 1`). (`arXiv:2612.05627`)

- **Date (UTC):** 2026-12-05T06:45:36Z
- **Original author(s):** Wei-Ting Wang, Ching-Ray Chang ([arXiv:2612.05627](https://arxiv.org/abs/2612.05627))
- **Contribution:** `contributions/2026-12-04_dtqw-dyn-circ-lean` (#6143)
- **Verification:** Python `0/0/0` (`a3118a17a4768b84`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal 1D DTQW Light-Cone Cardinality proving after `1 <= tStep` coin-shift steps from the origin, reachable lattice positions `[-tStep, +tStep]` have odd cardinality `(2 * tStep + 1) % 2 = 1` strictly exceeding `tStep` (`tStep < 2 * tStep + 1`). (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Discrete-Time Quantum Walk Ballistic Light-Cone Position Count) (`0/0/0`):** exact arithmetic audit (`a3118a17a4768b84`).
