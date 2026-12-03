# Sweep #2293 — Progress Report: Comparing Building Energy Modeling Approaches from Real-World Laboratory Buildings: Constructive Lean 4 Universal steady-state building heating-load theorem (`Q = U * (Tin - Tout)`, `U > 0`, `To2 < To1 < Tin`) (`arXiv:2612.03510`)

- **Date (UTC):** 2026-12-03T22:41:39Z
- **Original author(s):** Haozhen Cheng, Kevin Waiz, Felix Langner, Erfan Tajalli-Ardekani, Karl-Heinz Häfele, Andreas Geiger ([arXiv:2612.03510](https://arxiv.org/abs/2612.03510))
- **Contribution:** `contributions/2026-12-03_bem-thermal-load-lean` (#2224)
- **Verification:** Python `0/0/0` (`c867e37dfaeb7e35`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal steady-state building heating-load theorem (`Q = U * (Tin - Tout)`, `U > 0`, `To2 < To1 < Tin`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Living-Lab Building Energy Modeling (`BEM`): Envelope Heating-Demand Law) (`0/0/0`):** exact arithmetic audit (`c867e37dfaeb7e35`).
