# SealKV: Accurate Low-Bit KV Compression for Faster LLM Inference: Constructive Lean 4 Universal KV-quantization memory dominance proving low-bit KV precision (`bLow < bFP16`) strictly reduces total cache bit volume across `1 <= N` key-value entries (`N * bLow < N * bFP16`)

- **Original Paper:** Lijie Yang, Tri Dao, Ravi Netravali, Rajarshi Saha, Muhammed Fatih Balın, [arXiv:2612.02036](https://arxiv.org/abs/2612.02036)
- **Date (UTC):** 2026-12-04T09:44:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6c9bef057f06d622`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_sealkv_lowbit.py`](src/verify_sealkv_lowbit.py), [`lean/SealkvLowbit.lean`](lean/SealkvLowbit.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Lijie Yang, Tri Dao, Ravi Netravali, Rajarshi Saha, Muhammed Fatih Balın ([arXiv:2612.02036](https://arxiv.org/abs/2612.02036), *SealKV: Accurate Low-Bit KV Compression for Faster LLM Inference*) study SealKV: Accurate Low-Bit KV Compression for Faster LLM Inference.

## Our Verified Contribution

1. **Universal KV-quantization memory dominance proving low-bit KV precision (`bLow < bFP16`) strictly reduces total cache bit volume across `1 <= N` key-value entries (`N * bLow < N * bFP16`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SealKV Low-Bit KV-Cache Compression Bit-Footprint Dominance) (Python `0/0/0`, `6c9bef057f06d622`):** exact-Q/integer verification.
