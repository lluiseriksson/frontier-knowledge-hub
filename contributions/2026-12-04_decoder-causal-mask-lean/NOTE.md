# A Hands-On Introduction to Modern Decoder-Only Transformers: Constructive Lean 4 Universal causal-mask recurrence proving extending sequence length from `L` to `L + 1` adds exactly `L + 1` unmasked attention entries (`(L + 1) * (L + 2) = L * (L + 1) + 2 * (L + 1)`)

- **Original Paper:** Yang He, [arXiv:2612.01682](https://arxiv.org/abs/2612.01682)
- **Date (UTC):** 2026-12-04T09:44:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`10d17300bbe3b21b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_decoder_causal_mask.py`](src/verify_decoder_causal_mask.py), [`lean/DecoderCausalMask.lean`](lean/DecoderCausalMask.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Yang He ([arXiv:2612.01682](https://arxiv.org/abs/2612.01682), *A Hands-On Introduction to Modern Decoder-Only Transformers*) study A Hands-On Introduction to Modern Decoder-Only Transformers.

## Our Verified Contribution

1. **Universal causal-mask recurrence proving extending sequence length from `L` to `L + 1` adds exactly `L + 1` unmasked attention entries (`(L + 1) * (L + 2) = L * (L + 1) + 2 * (L + 1)`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Decoder-Only Transformer Causal-Mask Triangular Recurrence) (Python `0/0/0`, `10d17300bbe3b21b`):** exact-Q/integer verification.
