# Inferring cognitive profiles with cognition-conditioned deep inverse planning: Constructive Lean 4 Universal subtask-chaining search dominance proving splitting a depth-`2k` search (`s * s`) into two depth-`k` subtasks (`2 * s`) strictly reduces search complexity whenever `s >= 3`

- **Original Paper:** Sounak Banerjee, Deepak Edakkattil Gopinath, Bonnie Yang, Emily Sumner, Guy Rosman, Eugene Vinitsky, [arXiv:2612.04336](https://arxiv.org/abs/2612.04336)
- **Date (UTC):** 2026-12-04T02:34:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`10b7c583c7d4456e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_cog_subtask_decomp.py`](src/verify_cog_subtask_decomp.py), [`lean/CogSubtaskDecomp.lean`](lean/CogSubtaskDecomp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Sounak Banerjee, Deepak Edakkattil Gopinath, Bonnie Yang, Emily Sumner, Guy Rosman, Eugene Vinitsky ([arXiv:2612.04336](https://arxiv.org/abs/2612.04336), *Inferring cognitive profiles with cognition-conditioned deep inverse planning*) study Inferring cognitive profiles with cognition-conditioned deep inverse planning.

## Our Verified Contribution

1. **Universal subtask-chaining search dominance proving splitting a depth-`2k` search (`s * s`) into two depth-`k` subtasks (`2 * s`) strictly reduces search complexity whenever `s >= 3` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Bounded-Rationality Subtask Decomposition Search-Space Reduction) (Python `0/0/0`, `10b7c583c7d4456e`):** exact-Q/integer verification.
