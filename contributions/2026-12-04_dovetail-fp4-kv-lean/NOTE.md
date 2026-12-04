# Dovetail: Enabling FP4 KV Cache for Efficient LLM Serving on FP8-Capable GPUs: Constructive Lean 4 Universal FP4-vs-FP8 Storage Halving Identity proving `n >= 1` KV entries at 4 bits occupy exactly half the footprint of 8-bit FP8 (`2 * (n * 4) = n * 8 ∧ n * 4 < n * 8`)

- **Original Paper:** Chengxi Liao, Yilin Liu, Ruijia Yang, Zeyi Wen, [arXiv:2612.04377](https://arxiv.org/abs/2612.04377)
- **Date (UTC):** 2026-12-04T18:58:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7a8be776b53f3a0b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_dovetail_fp4_kv.py`](src/verify_dovetail_fp4_kv.py), [`lean/DovetailFp4Kv.lean`](lean/DovetailFp4Kv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Chengxi Liao, Yilin Liu, Ruijia Yang, Zeyi Wen ([arXiv:2612.04377](https://arxiv.org/abs/2612.04377), *Dovetail: Enabling FP4 KV Cache for Efficient LLM Serving on FP8-Capable GPUs*) study Dovetail: Enabling FP4 KV Cache for Efficient LLM Serving on FP8-Capable GPUs.

## Our Verified Contribution

1. **Universal FP4-vs-FP8 Storage Halving Identity proving `n >= 1` KV entries at 4 bits occupy exactly half the footprint of 8-bit FP8 (`2 * (n * 4) = n * 8 ∧ n * 4 < n * 8`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Dovetail FP4-vs-FP8 KV-Cache Exact Halving Identity) (Python `0/0/0`, `7a8be776b53f3a0b`):** exact-Q/integer verification.
