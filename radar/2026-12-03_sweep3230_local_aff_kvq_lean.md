# Sweep #3230 — Local Affine Quantization for KV Caches: From Shared Ranges to Prediction Error: Constructive Lean 4 Universal exact-softmax offset cancellation proving a persistent key-channel offset `c` cancels identically in every relative attention logit difference `q * (k1 + c) - q * (k2 + c) = q * (k1 - k2)` (`arXiv:2612.03029`)

- **Date (UTC):** 2026-12-04T04:51:26Z
- **Original author(s):** Shrey Shah, Rohith Kukkala ([arXiv:2612.03029](https://arxiv.org/abs/2612.03029))
- **Contribution:** `contributions/2026-12-03_local-aff-kvq-lean` (#3139)
- **Verification:** Python `0/0/0` (`17e3e6600d7a4cb8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal exact-softmax offset cancellation proving a persistent key-channel offset `c` cancels identically in every relative attention logit difference `q * (k1 + c) - q * (k2 + c) = q * (k1 - k2)` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Local Affine KV-Cache Persistent Channel-Offset Softmax Logit Cancellation) (`0/0/0`):** exact arithmetic audit (`17e3e6600d7a4cb8`).
