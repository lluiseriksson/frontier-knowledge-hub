# From Similarity to Evidence: Image Copy Detection by Predicting Transformation Sequences: Constructive Lean 4 Universal transformation-chain composition proving concatenating two atomic image-edit pipelines of lengths `a` and `b` followed by `c` preserves exact edit-chain depth associatively (`(a + b) + c = a + (b + c)`)

- **Original Paper:** Daniil Dorin, Kseniia Varlamova, Andrey Grabovoy, [arXiv:2612.01604](https://arxiv.org/abs/2612.01604)
- **Date (UTC):** 2026-12-04T09:45:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`fa9a8a4fac4ea570`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_img_copy_tx_seq.py`](src/verify_img_copy_tx_seq.py), [`lean/ImgCopyTxSeq.lean`](lean/ImgCopyTxSeq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Daniil Dorin, Kseniia Varlamova, Andrey Grabovoy ([arXiv:2612.01604](https://arxiv.org/abs/2612.01604), *From Similarity to Evidence: Image Copy Detection by Predicting Transformation Sequences*) study From Similarity to Evidence: Image Copy Detection by Predicting Transformation Sequences.

## Our Verified Contribution

1. **Universal transformation-chain composition proving concatenating two atomic image-edit pipelines of lengths `a` and `b` followed by `c` preserves exact edit-chain depth associatively (`(a + b) + c = a + (b + c)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Image-Copy Transformation-Sequence Length Additivity) (Python `0/0/0`, `fa9a8a4fac4ea570`):** exact-Q/integer verification.
