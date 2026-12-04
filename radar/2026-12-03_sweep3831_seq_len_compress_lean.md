# Sweep #3831 — Shorter Sequences, Faster Models: Sequence Length Compression as a Stackable Primitive for LLM Training and Inference: Constructive Lean 4 Universal quadratic attention speedup proving compressing sequence length (`sC < s0`) strictly reduces quadratic attention-matrix FLOPs (`sC * sC < s0 * s0`) for every `sC < s0 : Nat` (`arXiv:2612.02368`)

- **Date (UTC):** 2026-12-04T09:44:13Z
- **Original author(s):** Marc Neumann ([arXiv:2612.02368](https://arxiv.org/abs/2612.02368))
- **Contribution:** `contributions/2026-12-04_seq-len-compress-lean` (#3731)
- **Verification:** Python `0/0/0` (`df13738558f2f2b0`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal quadratic attention speedup proving compressing sequence length (`sC < s0`) strictly reduces quadratic attention-matrix FLOPs (`sC * sC < s0 * s0`) for every `sC < s0 : Nat` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Sequence-Length Compression Quadratic Self-Attention Compute Dominance) (`0/0/0`):** exact arithmetic audit (`df13738558f2f2b0`).
