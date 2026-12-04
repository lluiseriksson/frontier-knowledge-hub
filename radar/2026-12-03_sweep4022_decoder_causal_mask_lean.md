# Sweep #4022 — A Hands-On Introduction to Modern Decoder-Only Transformers: Constructive Lean 4 Universal causal-mask recurrence proving extending sequence length from `L` to `L + 1` adds exactly `L + 1` unmasked attention entries (`(L + 1) * (L + 2) = L * (L + 1) + 2 * (L + 1)`) (`arXiv:2612.01682`)

- **Date (UTC):** 2026-12-04T09:44:57Z
- **Original author(s):** Yang He ([arXiv:2612.01682](https://arxiv.org/abs/2612.01682))
- **Contribution:** `contributions/2026-12-04_decoder-causal-mask-lean` (#3922)
- **Verification:** Python `0/0/0` (`10d17300bbe3b21b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal causal-mask recurrence proving extending sequence length from `L` to `L + 1` adds exactly `L + 1` unmasked attention entries (`(L + 1) * (L + 2) = L * (L + 1) + 2 * (L + 1)`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Decoder-Only Transformer Causal-Mask Triangular Recurrence) (`0/0/0`):** exact arithmetic audit (`10d17300bbe3b21b`).
