# Laplacian Flows for Policy Learning: Constructive Lean 4 Universal Discrete Dirichlet-Energy Non-Negativity & Symmetry proving for any adjacent policy-potential values `u, v : Int`, edge energy `(u - v) * (u - v) >= 0` and `(u - v) * (u - v) = (v - u) * (v - u)`

- **Original Paper:** Xingrui Gu, Chuyi Jiang, Luckeciano Carvalho Melo, Mengyue Yang, Lin Li, [arXiv:2612.06006](https://arxiv.org/abs/2612.06006)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7af5e6343f095dc4`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_laplac_flow_rl.py`](src/verify_laplac_flow_rl.py), [`lean/LaplacFlowRl.lean`](lean/LaplacFlowRl.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Xingrui Gu, Chuyi Jiang, Luckeciano Carvalho Melo, Mengyue Yang, Lin Li ([arXiv:2612.06006](https://arxiv.org/abs/2612.06006), *Laplacian Flows for Policy Learning*) study Laplacian Flows for Policy Learning.

## Our Verified Contribution

1. **Universal Discrete Dirichlet-Energy Non-Negativity & Symmetry proving for any adjacent policy-potential values `u, v : Int`, edge energy `(u - v) * (u - v) >= 0` and `(u - v) * (u - v) = (v - u) * (v - u)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Laplacian Flows Discrete Graph Dirichlet Energy Non-Negativity) (Python `0/0/0`, `7af5e6343f095dc4`):** exact-Q/integer verification.
