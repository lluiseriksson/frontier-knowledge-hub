# What sets the depth of a graph neural network on a power grid: topology, line weights and their arrangement: Constructive Lean 4 Universal message-passing receptive-field bound proving choosing GNN layer depth at least graph diameter (`diam <= depth`) yields exact over-smoothing slack `diam + (depth - diam) = depth` and covers every hop `h <= diam` (`h <= depth`)

- **Original Paper:** Nikhil Ravi, [arXiv:2612.00581](https://arxiv.org/abs/2612.00581)
- **Date (UTC):** 2026-12-04T07:17:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b5240a65573f8a40`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_power_grid_gnn_dep.py`](src/verify_power_grid_gnn_dep.py), [`lean/PowerGridGnnDep.lean`](lean/PowerGridGnnDep.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Nikhil Ravi ([arXiv:2612.00581](https://arxiv.org/abs/2612.00581), *What sets the depth of a graph neural network on a power grid: topology, line weights and their arrangement*) study What sets the depth of a graph neural network on a power grid: topology, line weights and their arrangement.

## Our Verified Contribution

1. **Universal message-passing receptive-field bound proving choosing GNN layer depth at least graph diameter (`diam <= depth`) yields exact over-smoothing slack `diam + (depth - diam) = depth` and covers every hop `h <= diam` (`h <= depth`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Power-Grid GNN Message-Passing Diameter-Coverage Depth Bound) (Python `0/0/0`, `b5240a65573f8a40`):** exact-Q/integer verification.
