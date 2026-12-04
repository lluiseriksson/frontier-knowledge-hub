# Sweep #5296 — Counterexample-Aware Influence Routing for Budgeted LLM Reasoning: Constructive Lean 4 Universal Counterexample-Pruning Compute Bound proving pruning `bCex >= 1` falsified reasoning paths (`bRun + bCex = bTot`) strictly lowers token spend `bRun * tPath < bTot * tPath` for `tPath >= 1` (`arXiv:2612.05356`)

- **Date (UTC):** 2026-12-04T22:26:58Z
- **Original author(s):** Yi Zhang, Qiang Song, Cheying Li, Rui Xu, Lele Zhao, Jie Wang ([arXiv:2612.05356](https://arxiv.org/abs/2612.05356))
- **Contribution:** `contributions/2026-12-04_cex-infl-route-lean` (#5132)
- **Verification:** Python `0/0/0` (`1b1ff5be43c0254a`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Counterexample-Pruning Compute Bound proving pruning `bCex >= 1` falsified reasoning paths (`bRun + bCex = bTot`) strictly lowers token spend `bRun * tPath < bTot * tPath` for `tPath >= 1` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Counterexample-Aware Influence Routing Budgeted-Reasoning Branch-Pruning Bound) (`0/0/0`):** exact arithmetic audit (`1b1ff5be43c0254a`).
