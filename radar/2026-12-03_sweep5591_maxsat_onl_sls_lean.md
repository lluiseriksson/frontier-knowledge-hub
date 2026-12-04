# Sweep #5591 — From Static Portfolios to Online Switching: Robust MaxSAT Stochastic Local Search with Trajectory-Aware Selection: Constructive Lean 4 Universal MaxSAT Clause Conservation proving an online-switched move eliminating `1 <= d <= unsat0` falsified clauses strictly increases satisfied clauses `sat0 < sat0 + d` while conserving total formula clauses `(sat0 + d) + (unsat0 - d) = sat0 + unsat0` (`arXiv:2612.05946`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Furong Ye, Jianqiang Wang, Chuan Luo, Yi Chu, Thomas Bäck, Niki van Stein ([arXiv:2612.05946](https://arxiv.org/abs/2612.05946))
- **Contribution:** `contributions/2026-12-04_maxsat-onl-sls-lean` (#5427)
- **Verification:** Python `0/0/0` (`22c5475e6309fbb4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal MaxSAT Clause Conservation proving an online-switched move eliminating `1 <= d <= unsat0` falsified clauses strictly increases satisfied clauses `sat0 < sat0 + d` while conserving total formula clauses `(sat0 + d) + (unsat0 - d) = sat0 + unsat0` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (MaxSAT Online-Switching SLS Clause-Satisfaction Conservation) (`0/0/0`):** exact arithmetic audit (`22c5475e6309fbb4`).
