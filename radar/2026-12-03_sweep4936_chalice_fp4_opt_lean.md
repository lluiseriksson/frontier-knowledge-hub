# Sweep #4936 — CHALICE: Hardware-Legal Code and Scale Optimization for FP4 Quantization: Constructive Lean 4 Universal FP4 Bit-Compression Identity proving quantizing `nW` weights with shared block scale overhead `sBits` satisfies `nW * 4 + sBits <= nW * 16` whenever `sBits <= nW * 12`, and exact `4 * (nW * 4) = nW * 16` (`arXiv:2612.04850`)

- **Date (UTC):** 2026-12-04T18:59:22Z
- **Original author(s):** Hongyaoxing Gu, Keke Li, Zhuoyuan Wu, Hengrui Ma, Ruilin Hu, Jun Zhang, Xinle Du, Jie Zhang, Wei Zhang, Yue Li, Mingcheng Wan ([arXiv:2612.04850](https://arxiv.org/abs/2612.04850))
- **Contribution:** `contributions/2026-12-04_chalice-fp4-opt-lean` (#4790)
- **Verification:** Python `0/0/0` (`e3cde1fb609e04e2`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal FP4 Bit-Compression Identity proving quantizing `nW` weights with shared block scale overhead `sBits` satisfies `nW * 4 + sBits <= nW * 16` whenever `sBits <= nW * 12`, and exact `4 * (nW * 4) = nW * 16` (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (CHALICE Hardware-Legal FP4-vs-FP16 Exact 4x Bit-Footprint Compression Bound) (`0/0/0`):** exact arithmetic audit (`e3cde1fb609e04e2`).
