# Sweep #577 — FLEX-E Embedded Linear Feasibility Solver: Constructive Lean 4 Dimension-Universal Farkas Certificate Soundness & Phase-I Singleton-Slack Equivalence (`arXiv:2612.02120`)

- **Date (UTC):** 2026-12-03T02:44:33Z
- **Original author(s):** Andrea Ghezzi, Jonathan Frey, Anton Pozharskiy, Gianluca Frison & Moritz Diehl ([arXiv:2612.02120](https://arxiv.org/abs/2612.02120))
- **Contribution:** `contributions/2026-12-03_flexe-linear-feasibility-farkas-soundness-and-slack-lean` (#561)
- **Verification:** Python `0/0/0` (`6238519da1b8d67a`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Key verified results:**
  - **Dimension-Universal Farkas Soundness & Singleton-Slack Equivalence (Lean 4 `3/3`, `0 Classical.choice`):** proves `y^T(Ax) = (A^Ty)^Tx`, Farkas infeasibility soundness for all `(m, n)`, and `Ax<=b <-> ∃ s>=0, Ax+s=b`.
  - **298-Check Embedded LP Audit (`0/0/0`):** verifies 234 Farkas probes across 4 instances and 64 slack checks.
