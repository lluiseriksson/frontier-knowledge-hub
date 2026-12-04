# Dual-Band Attention: Efficient LLM Inference With Lightweight Block Sparsity Estimation: Constructive Lean 4 Universal block-sparse attention speedup proving retaining strictly fewer active blocks than dense attention (`k < N`) with non-empty block area (`1 <= bArea`) strictly reduces attention MACs (`k * bArea < N * bArea`)

- **Original Paper:** Zheng Liu, Kaixin Huang, Jiaxi Li, Meng Hao, Weizhe Zhang, Hui He, [arXiv:2612.01823](https://arxiv.org/abs/2612.01823)
- **Date (UTC):** 2026-12-04T09:44:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2ac7b1275b61bfaa`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dualband_block_sparse.py`](src/verify_dualband_block_sparse.py), [`lean/DualbandBlockSparse.lean`](lean/DualbandBlockSparse.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Zheng Liu, Kaixin Huang, Jiaxi Li, Meng Hao, Weizhe Zhang, Hui He ([arXiv:2612.01823](https://arxiv.org/abs/2612.01823), *Dual-Band Attention: Efficient LLM Inference With Lightweight Block Sparsity Estimation*) study Dual-Band Attention: Efficient LLM Inference With Lightweight Block Sparsity Estimation.

## Our Verified Contribution

1. **Universal block-sparse attention speedup proving retaining strictly fewer active blocks than dense attention (`k < N`) with non-empty block area (`1 <= bArea`) strictly reduces attention MACs (`k * bArea < N * bArea`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Dual-Band Attention Block-Sparsity Compute Dominance) (Python `0/0/0`, `2ac7b1275b61bfaa`):** exact-Q/integer verification.
