# Sweep #3606 — An adaptive Boris correction for magnetohydrodynamics: Constructive Lean 4 Universal MHD CFL-relaxation bound proving Boris-capped Alfvén speed (`vBoris < vAlfven`) strictly lowers single-step Courant displacement (`dt * vBoris < dt * vAlfven`) for every positive timestep `1 <= dt` (`arXiv:2612.00378`)

- **Date (UTC):** 2026-12-04T07:17:35Z
- **Original author(s):** Chong-Chong He ([arXiv:2612.00378](https://arxiv.org/abs/2612.00378))
- **Contribution:** `contributions/2026-12-04_boris-mhd-adapt-lean` (#3505)
- **Verification:** Python `0/0/0` (`e95f6d5fdd339b24`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal MHD CFL-relaxation bound proving Boris-capped Alfvén speed (`vBoris < vAlfven`) strictly lowers single-step Courant displacement (`dt * vBoris < dt * vAlfven`) for every positive timestep `1 <= dt` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Adaptive Boris-MHD Reduced-Alfvén-Speed CFL Stability Dominance) (`0/0/0`):** exact arithmetic audit (`e95f6d5fdd339b24`).
