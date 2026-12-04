# Local Affine Quantization for KV Caches: From Shared Ranges to Prediction Error: Constructive Lean 4 Universal exact-softmax offset cancellation proving a persistent key-channel offset `c` cancels identically in every relative attention logit difference `q * (k1 + c) - q * (k2 + c) = q * (k1 - k2)`

- **Original Paper:** Shrey Shah, Rohith Kukkala, [arXiv:2612.03029](https://arxiv.org/abs/2612.03029)
- **Date (UTC):** 2026-12-04T04:51:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`17e3e6600d7a4cb8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_local_aff_kvq.py`](src/verify_local_aff_kvq.py), [`lean/LocalAffKvq.lean`](lean/LocalAffKvq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shrey Shah, Rohith Kukkala ([arXiv:2612.03029](https://arxiv.org/abs/2612.03029), *Local Affine Quantization for KV Caches: From Shared Ranges to Prediction Error*) study Local Affine Quantization for KV Caches: From Shared Ranges to Prediction Error.

## Our Verified Contribution

1. **Universal exact-softmax offset cancellation proving a persistent key-channel offset `c` cancels identically in every relative attention logit difference `q * (k1 + c) - q * (k2 + c) = q * (k1 - k2)` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Local Affine KV-Cache Persistent Channel-Offset Softmax Logit Cancellation) (Python `0/0/0`, `17e3e6600d7a4cb8`):** exact-Q/integer verification.
