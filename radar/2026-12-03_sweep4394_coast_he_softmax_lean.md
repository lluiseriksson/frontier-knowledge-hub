# Sweep #4394 — COAST: Accurate and Efficient Homomorphic Softmax via Anchor Error Cancellation: Constructive Lean 4 Universal homomorphic-softmax invariance proving subtracting a shared anchor offset `a` from encrypted logits `z1, z2` preserves exact pairwise softmax exponent differences (`(z1 - a) - (z2 - a) = z1 - z2`) (`arXiv:2612.00710`)

- **Date (UTC):** 2026-12-04T12:05:49Z
- **Original author(s):** Rui Li, Wenyuan Wu, Weijie Miao ([arXiv:2612.00710](https://arxiv.org/abs/2612.00710))
- **Contribution:** `contributions/2026-12-04_coast-he-softmax-lean` (#4291)
- **Verification:** Python `0/0/0` (`853326e178f59fa5`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal homomorphic-softmax invariance proving subtracting a shared anchor offset `a` from encrypted logits `z1, z2` preserves exact pairwise softmax exponent differences (`(z1 - a) - (z2 - a) = z1 - z2`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (COAST Homomorphic-Softmax Anchor-Shift Logit-Difference Invariance) (`0/0/0`):** exact arithmetic audit (`853326e178f59fa5`).
