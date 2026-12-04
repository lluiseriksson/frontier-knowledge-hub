# TARS: Transferable Assembly of Reusable Subtasks via Reinforcement Learning: Constructive Lean 4 Universal subtask-reuse amortization proving composing `T` downstream tasks (`S < T`) each needing `1 <= K` subtask slots from a compact library of `S` reusable skills trains strictly fewer policies than learning per-task skills (`S < T * K`)

- **Original Paper:** Namgi Kim, Sungsu Hur, Jinyoung Choi, Dongwan Kim, Bohyung Han, [arXiv:2612.01269](https://arxiv.org/abs/2612.01269)
- **Date (UTC):** 2026-12-04T09:45:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a24428c6a1c5c249`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_tars_subtask_reuse.py`](src/verify_tars_subtask_reuse.py), [`lean/TarsSubtaskReuse.lean`](lean/TarsSubtaskReuse.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Namgi Kim, Sungsu Hur, Jinyoung Choi, Dongwan Kim, Bohyung Han ([arXiv:2612.01269](https://arxiv.org/abs/2612.01269), *TARS: Transferable Assembly of Reusable Subtasks via Reinforcement Learning*) study TARS: Transferable Assembly of Reusable Subtasks via Reinforcement Learning.

## Our Verified Contribution

1. **Universal subtask-reuse amortization proving composing `T` downstream tasks (`S < T`) each needing `1 <= K` subtask slots from a compact library of `S` reusable skills trains strictly fewer policies than learning per-task skills (`S < T * K`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TARS Reusable-Subtask Library Combinatorial Compression) (Python `0/0/0`, `a24428c6a1c5c249`):** exact-Q/integer verification.
