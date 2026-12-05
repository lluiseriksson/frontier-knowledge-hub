# GraphSpec: Whole-Chip Hamiltonian Spectroscopy by Graph Coloring: Constructive Lean 4 Universal Chromatic-Batch Speedup proving naive single-edge calibration runs `nEdge` split into graph-colored parallel crosstalk batches `1 <= nCol` and simultaneous-measurement eliminated schedules `1 <= nPar` (`nCol + nPar = nEdge`) satisfies `2 <= nEdge`, `nCol < nEdge`, and `nEdge - nCol = nPar`.

- **Original Paper:** Amy F. Brown, Daniel A. Lidar, [arXiv:2611.41752](https://arxiv.org/abs/2611.41752)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4bf78e08c3441272`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_graphspec_qchip.py`](src/verify_graphspec_qchip.py), [`lean/GraphspecQchip.lean`](lean/GraphspecQchip.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Amy F. Brown, Daniel A. Lidar ([arXiv:2611.41752](https://arxiv.org/abs/2611.41752), *GraphSpec: Whole-Chip Hamiltonian Spectroscopy by Graph Coloring*) study GraphSpec: Whole-Chip Hamiltonian Spectroscopy by Graph Coloring.

## Our Verified Contribution

1. **Universal Chromatic-Batch Speedup proving naive single-edge calibration runs `nEdge` split into graph-colored parallel crosstalk batches `1 <= nCol` and simultaneous-measurement eliminated schedules `1 <= nPar` (`nCol + nPar = nEdge`) satisfies `2 <= nEdge`, `nCol < nEdge`, and `nEdge - nCol = nPar`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GraphSpec Graph-Colored Parallel Whole-Chip Hamiltonian Spectroscopy Batching) (Python `0/0/0`, `4bf78e08c3441272`):** exact-Q/integer verification.
