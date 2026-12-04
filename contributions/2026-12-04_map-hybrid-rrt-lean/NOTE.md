# A Map-Aware Hybrid Backtracking Strategy for Random-Tree-Based Robotic Exploration: Constructive Lean 4 Universal RRT-Expansion Tree Invariant proving that extending a connected exploration tree (`e + 1 = v`) by attaching `k` new collision-free frontier branches (`v' = v + k`, `e' = e + k`) strictly preserves the acyclic tree invariant `e' + 1 = v'`

- **Original Paper:** Haitham El-Hussieny, [arXiv:2612.05378](https://arxiv.org/abs/2612.05378)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`975365c71895ab8e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_map_hybrid_rrt.py`](src/verify_map_hybrid_rrt.py), [`lean/MapHybridRrt.lean`](lean/MapHybridRrt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haitham El-Hussieny ([arXiv:2612.05378](https://arxiv.org/abs/2612.05378), *A Map-Aware Hybrid Backtracking Strategy for Random-Tree-Based Robotic Exploration*) study A Map-Aware Hybrid Backtracking Strategy for Random-Tree-Based Robotic Exploration.

## Our Verified Contribution

1. **Universal RRT-Expansion Tree Invariant proving that extending a connected exploration tree (`e + 1 = v`) by attaching `k` new collision-free frontier branches (`v' = v + k`, `e' = e + k`) strictly preserves the acyclic tree invariant `e' + 1 = v'` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Map-Aware Hybrid RRT Exploration Tree Vertex-Edge Invariant Preservation) (Python `0/0/0`, `975365c71895ab8e`):** exact-Q/integer verification.
