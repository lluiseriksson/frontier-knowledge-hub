# TrajRoformer: Learning-based Sparse Trajectory Recovery without Dense Training Data: Constructive Lean 4 Universal trajectory densification bound proving subdividing each of `S` sparse intervals (`1 <= S`) into `2 <= K` recovered sub-steps strictly expands sequence resolution (`S + 1 < S * K + 1`)

- **Original Paper:** Yan Lin, Liwei Deng, Jilin Hu, Christian S. Jensen, Shengnan Guo, Huaiyu Wan, [arXiv:2612.01695](https://arxiv.org/abs/2612.01695)
- **Date (UTC):** 2026-12-04T09:44:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`aa13d8511ec5db88`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_trajroformer_gap_fill.py`](src/verify_trajroformer_gap_fill.py), [`lean/TrajroformerGapFill.lean`](lean/TrajroformerGapFill.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yan Lin, Liwei Deng, Jilin Hu, Christian S. Jensen, Shengnan Guo, Huaiyu Wan ([arXiv:2612.01695](https://arxiv.org/abs/2612.01695), *TrajRoformer: Learning-based Sparse Trajectory Recovery without Dense Training Data*) study TrajRoformer: Learning-based Sparse Trajectory Recovery without Dense Training Data.

## Our Verified Contribution

1. **Universal trajectory densification bound proving subdividing each of `S` sparse intervals (`1 <= S`) into `2 <= K` recovered sub-steps strictly expands sequence resolution (`S + 1 < S * K + 1`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (TrajRoformer Sparse-to-Dense Trajectory Densification Bound) (Python `0/0/0`, `aa13d8511ec5db88`):** exact-Q/integer verification.
