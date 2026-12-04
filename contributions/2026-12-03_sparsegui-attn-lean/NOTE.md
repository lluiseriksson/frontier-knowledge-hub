# SparseGUI: Accelerating Long-Horizon GUI Agents with Learned Sparse Attention: Constructive Lean 4 Universal sparse-attention scaling bound proving attending to `k < N` query-selected historical screenshot tokens across head dimension `1 <= d` strictly lowers per-step attention work (`k * d < N * d`)

- **Original Paper:** Qianran Ma, Xiao Liang, Lu Lu, Lyle Ungar, [arXiv:2612.02762](https://arxiv.org/abs/2612.02762)
- **Date (UTC):** 2026-12-04T04:51:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`eef4af262f2e51df`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sparsegui_attn.py`](src/verify_sparsegui_attn.py), [`lean/SparseguiAttn.lean`](lean/SparseguiAttn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qianran Ma, Xiao Liang, Lu Lu, Lyle Ungar ([arXiv:2612.02762](https://arxiv.org/abs/2612.02762), *SparseGUI: Accelerating Long-Horizon GUI Agents with Learned Sparse Attention*) study SparseGUI: Accelerating Long-Horizon GUI Agents with Learned Sparse Attention.

## Our Verified Contribution

1. **Universal sparse-attention scaling bound proving attending to `k < N` query-selected historical screenshot tokens across head dimension `1 <= d` strictly lowers per-step attention work (`k * d < N * d`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SparseGUI Long-Horizon Learned-Sparse Attention Compute Dominance) (Python `0/0/0`, `eef4af262f2e51df`):** exact-Q/integer verification.
