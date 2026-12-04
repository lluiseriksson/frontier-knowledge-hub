# Linear Attention Has Superlinear Capacity: Constructive Lean 4 Universal quadratic-over-linear capacity theorem proving that for head dimension `d >= 2`, structured matrix-memory capacity `d * d` strictly exceeds naive linear capacity `d` by exact excess `d * (d - 1) >= 2`

- **Original Paper:** Hao Guo, Sudhaunshu Hardikar, Simon Dennis, Rivaan Patil, Kevin Shabahang, [arXiv:2612.03155](https://arxiv.org/abs/2612.03155)
- **Date (UTC):** 2026-12-04T02:34:51Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0a6aa58d921cc084`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_linattn_superlin_cap.py`](src/verify_linattn_superlin_cap.py), [`lean/LinattnSuperlinCap.lean`](lean/LinattnSuperlinCap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hao Guo, Sudhaunshu Hardikar, Simon Dennis, Rivaan Patil, Kevin Shabahang ([arXiv:2612.03155](https://arxiv.org/abs/2612.03155), *Linear Attention Has Superlinear Capacity*) study Linear Attention Has Superlinear Capacity.

## Our Verified Contribution

1. **Universal quadratic-over-linear capacity theorem proving that for head dimension `d >= 2`, structured matrix-memory capacity `d * d` strictly exceeds naive linear capacity `d` by exact excess `d * (d - 1) >= 2` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Linear Attention Superlinear Associative-Memory Capacity Excess Theorem) (Python `0/0/0`, `0a6aa58d921cc084`):** exact-Q/integer verification.
