# Sweep #4724 — Dovetail: Enabling FP4 KV Cache for Efficient LLM Serving on FP8-Capable GPUs: Constructive Lean 4 Universal FP4-vs-FP8 Storage Halving Identity proving `n >= 1` KV entries at 4 bits occupy exactly half the footprint of 8-bit FP8 (`2 * (n * 4) = n * 8 ∧ n * 4 < n * 8`) (`arXiv:2612.04377`)

- **Date (UTC):** 2026-12-04T18:58:11Z
- **Original author(s):** Chengxi Liao, Yilin Liu, Ruijia Yang, Zeyi Wen ([arXiv:2612.04377](https://arxiv.org/abs/2612.04377))
- **Contribution:** `contributions/2026-12-04_dovetail-fp4-kv-lean` (#4578)
- **Verification:** Python `0/0/0` (`7a8be776b53f3a0b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal FP4-vs-FP8 Storage Halving Identity proving `n >= 1` KV entries at 4 bits occupy exactly half the footprint of 8-bit FP8 (`2 * (n * 4) = n * 8 ∧ n * 4 < n * 8`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Dovetail FP4-vs-FP8 KV-Cache Exact Halving Identity) (`0/0/0`):** exact arithmetic audit (`7a8be776b53f3a0b`).
