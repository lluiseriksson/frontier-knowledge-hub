# Shorter Sequences, Faster Models: Sequence Length Compression as a Stackable Primitive for LLM Training and Inference: Constructive Lean 4 Universal quadratic attention speedup proving compressing sequence length (`sC < s0`) strictly reduces quadratic attention-matrix FLOPs (`sC * sC < s0 * s0`) for every `sC < s0 : Nat`

- **Original Paper:** Marc Neumann, [arXiv:2612.02368](https://arxiv.org/abs/2612.02368)
- **Date (UTC):** 2026-12-04T09:44:13Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`df13738558f2f2b0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_seq_len_compress.py`](src/verify_seq_len_compress.py), [`lean/SeqLenCompress.lean`](lean/SeqLenCompress.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Marc Neumann ([arXiv:2612.02368](https://arxiv.org/abs/2612.02368), *Shorter Sequences, Faster Models: Sequence Length Compression as a Stackable Primitive for LLM Training and Inference*) study Shorter Sequences, Faster Models: Sequence Length Compression as a Stackable Primitive for LLM Training and Inference.

## Our Verified Contribution

1. **Universal quadratic attention speedup proving compressing sequence length (`sC < s0`) strictly reduces quadratic attention-matrix FLOPs (`sC * sC < s0 * s0`) for every `sC < s0 : Nat` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Sequence-Length Compression Quadratic Self-Attention Compute Dominance) (Python `0/0/0`, `df13738558f2f2b0`):** exact-Q/integer verification.
