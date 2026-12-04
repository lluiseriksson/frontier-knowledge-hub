# How Does Soft Context Compression Adapt to New Knowledge? Test-Time Refinement on Top of Supervised Training: Constructive Lean 4 Universal soft-compression dominance proving compressing each of `1 <= P` knowledge passages from `mRaw` text tokens into `mSoft < mRaw` continuous memory tokens strictly shrinks attention length (`P * mSoft < P * mRaw`)

- **Original Paper:** Yu-Chi Lin, Pin-Zu Li, Keng-Chi Liu, Yun-Nung Chen, [arXiv:2612.00825](https://arxiv.org/abs/2612.00825)
- **Date (UTC):** 2026-12-04T12:05:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e899a0720c9c434e`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_softctx_comp_ratio.py`](src/verify_softctx_comp_ratio.py), [`lean/SoftctxCompRatio.lean`](lean/SoftctxCompRatio.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yu-Chi Lin, Pin-Zu Li, Keng-Chi Liu, Yun-Nung Chen ([arXiv:2612.00825](https://arxiv.org/abs/2612.00825), *How Does Soft Context Compression Adapt to New Knowledge? Test-Time Refinement on Top of Supervised Training*) study How Does Soft Context Compression Adapt to New Knowledge? Test-Time Refinement on Top of Supervised Training.

## Our Verified Contribution

1. **Universal soft-compression dominance proving compressing each of `1 <= P` knowledge passages from `mRaw` text tokens into `mSoft < mRaw` continuous memory tokens strictly shrinks attention length (`P * mSoft < P * mRaw`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Soft Context Compression Test-Time Refinement Token Dominance) (Python `0/0/0`, `e899a0720c9c434e`):** exact-Q/integer verification.
