# Sweep #7875 — GraphSpec: Whole-Chip Hamiltonian Spectroscopy by Graph Coloring: Constructive Lean 4 Universal Chromatic-Batch Speedup proving naive single-edge calibration runs `nEdge` split into graph-colored parallel crosstalk batches `1 <= nCol` and simultaneous-measurement eliminated schedules `1 <= nPar` (`nCol + nPar = nEdge`) satisfies `2 <= nEdge`, `nCol < nEdge`, and `nEdge - nCol = nPar`. (`arXiv:2611.41752`)

- **Date (UTC):** 2026-12-05T15:13:18Z
- **Original author(s):** Amy F. Brown, Daniel A. Lidar ([arXiv:2611.41752](https://arxiv.org/abs/2611.41752))
- **Contribution:** `contributions/2026-12-04_graphspec-qchip-lean` (#7607)
- **Verification:** Python `0/0/0` (`4bf78e08c3441272`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Chromatic-Batch Speedup proving naive single-edge calibration runs `nEdge` split into graph-colored parallel crosstalk batches `1 <= nCol` and simultaneous-measurement eliminated schedules `1 <= nPar` (`nCol + nPar = nEdge`) satisfies `2 <= nEdge`, `nCol < nEdge`, and `nEdge - nCol = nPar`. (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (GraphSpec Graph-Colored Parallel Whole-Chip Hamiltonian Spectroscopy Batching) (`0/0/0`):** exact arithmetic audit (`4bf78e08c3441272`).
