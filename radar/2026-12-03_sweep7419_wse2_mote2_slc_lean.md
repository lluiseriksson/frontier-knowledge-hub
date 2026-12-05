# Sweep #7419 — Spin Loop Currents and Bulk-Edge Structure in Correlated Topological States of WSe$_2$/MoTe$_2$ Bilayers: Constructive Lean 4 Universal Bulk-Edge Current Partition proving total spin-current weight `jTot` split into closed bulk spin-loop currents `jBulk` and topological boundary edge currents `1 <= jEdge` (`jBulk + jEdge = jTot`) satisfies `jBulk < jTot` and `jTot - jBulk = jEdge`. (`arXiv:2611.34880`)

- **Date (UTC):** 2026-12-05T13:50:46Z
- **Original author(s):** Po-Jui Chen, Kevin P. Lucht, Andreas Gleis et al. ([arXiv:2611.34880](https://arxiv.org/abs/2611.34880))
- **Contribution:** `contributions/2026-12-04_wse2-mote2-slc-lean` (#7157)
- **Verification:** Python `0/0/0` (`b357d8abb3817f39`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Bulk-Edge Current Partition proving total spin-current weight `jTot` split into closed bulk spin-loop currents `jBulk` and topological boundary edge currents `1 <= jEdge` (`jBulk + jEdge = jTot`) satisfies `jBulk < jTot` and `jTot - jBulk = jEdge`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (WSe2/MoTe2 Correlated Topological-State Bulk-Loop vs Chiral-Edge Current Split) (`0/0/0`):** exact arithmetic audit (`b357d8abb3817f39`).
