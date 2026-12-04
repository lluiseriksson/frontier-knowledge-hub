# Beyond Point-wise Matching: Diversity-Aware Data Selection for Instruction Tuning via Gradient Subspace Optimization: Constructive Lean 4 Universal data-selection budget bound proving spanning an `r`-dimensional gradient subspace with `k` diverse examples (`r <= k`) drawn strictly inside a larger pool (`k < N`) leaves strictly positive pruned pool savings (`r < N` and `1 <= N - k`)

- **Original Paper:** Jiyu Tian, Jiyuan Gan, Runfa Zhang, Mingchu Li, [arXiv:2612.01578](https://arxiv.org/abs/2612.01578)
- **Date (UTC):** 2026-12-04T09:45:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`74acbace93b1203f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_grad_subspace_div.py`](src/verify_grad_subspace_div.py), [`lean/GradSubspaceDiv.lean`](lean/GradSubspaceDiv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiyu Tian, Jiyuan Gan, Runfa Zhang, Mingchu Li ([arXiv:2612.01578](https://arxiv.org/abs/2612.01578), *Beyond Point-wise Matching: Diversity-Aware Data Selection for Instruction Tuning via Gradient Subspace Optimization*) study Beyond Point-wise Matching: Diversity-Aware Data Selection for Instruction Tuning via Gradient Subspace Optimization.

## Our Verified Contribution

1. **Universal data-selection budget bound proving spanning an `r`-dimensional gradient subspace with `k` diverse examples (`r <= k`) drawn strictly inside a larger pool (`k < N`) leaves strictly positive pruned pool savings (`r < N` and `1 <= N - k`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Gradient-Subspace Diversity-Aware Subset Compression Bound) (Python `0/0/0`, `74acbace93b1203f`):** exact-Q/integer verification.
