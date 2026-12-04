# Sweep #3976 — Dual-Band Attention: Efficient LLM Inference With Lightweight Block Sparsity Estimation: Constructive Lean 4 Universal block-sparse attention speedup proving retaining strictly fewer active blocks than dense attention (`k < N`) with non-empty block area (`1 <= bArea`) strictly reduces attention MACs (`k * bArea < N * bArea`) (`arXiv:2612.01823`)

- **Date (UTC):** 2026-12-04T09:44:47Z
- **Original author(s):** Zheng Liu, Kaixin Huang, Jiaxi Li, Meng Hao, Weizhe Zhang, Hui He ([arXiv:2612.01823](https://arxiv.org/abs/2612.01823))
- **Contribution:** `contributions/2026-12-04_dualband-block-sparse-lean` (#3876)
- **Verification:** Python `0/0/0` (`2ac7b1275b61bfaa`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal block-sparse attention speedup proving retaining strictly fewer active blocks than dense attention (`k < N`) with non-empty block area (`1 <= bArea`) strictly reduces attention MACs (`k * bArea < N * bArea`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Dual-Band Attention Block-Sparsity Compute Dominance) (`0/0/0`):** exact arithmetic audit (`2ac7b1275b61bfaa`).
