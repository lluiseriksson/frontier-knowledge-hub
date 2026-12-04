# Sweep #3911 — SealKV: Accurate Low-Bit KV Compression for Faster LLM Inference: Constructive Lean 4 Universal KV-quantization memory dominance proving low-bit KV precision (`bLow < bFP16`) strictly reduces total cache bit volume across `1 <= N` key-value entries (`N * bLow < N * bFP16`) (`arXiv:2612.02036`)

- **Date (UTC):** 2026-12-04T09:44:31Z
- **Original author(s):** Lijie Yang, Tri Dao, Ravi Netravali, Rajarshi Saha, Muhammed Fatih Balın ([arXiv:2612.02036](https://arxiv.org/abs/2612.02036))
- **Contribution:** `contributions/2026-12-04_sealkv-lowbit-lean` (#3811)
- **Verification:** Python `0/0/0` (`6c9bef057f06d622`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal KV-quantization memory dominance proving low-bit KV precision (`bLow < bFP16`) strictly reduces total cache bit volume across `1 <= N` key-value entries (`N * bLow < N * bFP16`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (SealKV Low-Bit KV-Cache Compression Bit-Footprint Dominance) (`0/0/0`):** exact arithmetic audit (`6c9bef057f06d622`).
