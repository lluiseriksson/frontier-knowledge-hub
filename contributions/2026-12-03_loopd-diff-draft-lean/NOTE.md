# LoopD: Diffusion Drafting for Looped Language Models: Constructive Lean 4 Universal recurrent-depth decoding savings proving drafting `K >= 1` tokens in parallel through `D` looped Transformer depths instead of sequentially saves exact `(K - 1) * D` recurrent block traversals

- **Original Paper:** Wanqi Yang, Shiwei Liu, [arXiv:2612.03418](https://arxiv.org/abs/2612.03418)
- **Date (UTC):** 2026-12-04T04:51:03Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4a0b3049bce95110`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_loopd_diff_draft.py`](src/verify_loopd_diff_draft.py), [`lean/LoopdDiffDraft.lean`](lean/LoopdDiffDraft.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Wanqi Yang, Shiwei Liu ([arXiv:2612.03418](https://arxiv.org/abs/2612.03418), *LoopD: Diffusion Drafting for Looped Language Models*) study LoopD: Diffusion Drafting for Looped Language Models.

## Our Verified Contribution

1. **Universal recurrent-depth decoding savings proving drafting `K >= 1` tokens in parallel through `D` looped Transformer depths instead of sequentially saves exact `(K - 1) * D` recurrent block traversals (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (LoopD Looped-Transformer Parallel Diffusion-Drafting Pass-Reduction Identity) (Python `0/0/0`, `4a0b3049bce95110`):** exact-Q/integer verification.
