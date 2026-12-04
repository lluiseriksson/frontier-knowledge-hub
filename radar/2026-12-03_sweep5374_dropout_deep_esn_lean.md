# Sweep #5374 — Understanding the Role of Dropout in Deep Echo State Networks: Constructive Lean 4 Universal Reservoir-Dropout Conservation proving active reservoir neurons `nAct` plus dropped neurons `nDrop` (`nAct + nDrop = nRes`) across `L >= 1` stacked ESN layers preserve `L * nAct + L * nDrop = L * nRes` (`arXiv:2612.05500`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Mario Mallea, Àngela Nebot, Francisco Mugica ([arXiv:2612.05500](https://arxiv.org/abs/2612.05500))
- **Contribution:** `contributions/2026-12-04_dropout-deep-esn-lean` (#5210)
- **Verification:** Python `0/0/0` (`ee08dcff7ea519da`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Reservoir-Dropout Conservation proving active reservoir neurons `nAct` plus dropped neurons `nDrop` (`nAct + nDrop = nRes`) across `L >= 1` stacked ESN layers preserve `L * nAct + L * nDrop = L * nRes` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Deep Echo State Network Dropout Reservoir-Unit Partition Conservation) (`0/0/0`):** exact arithmetic audit (`ee08dcff7ea519da`).
