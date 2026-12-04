# Sweep #3988 — Measured Once: How Far Do Visual-Token Reduction Speedups Travel Across Hardware?: Constructive Lean 4 Universal Amdahl hardware-transfer latency bound proving even when visual-token compute strictly decreases (`tRed < tFull`), total end-to-end latency remains strictly lower-bounded by fixed hardware overhead `tFix` while still improving (`tFix <= tFix + tRed` and `tFix + tRed < tFix + tFull`) (`arXiv:2612.01766`)

- **Date (UTC):** 2026-12-04T09:44:50Z
- **Original author(s):** Syed Ahad, Safi Haider Rizvi, Muhammad Rizwan Tahir, Muhammad Mansoor Baig ([arXiv:2612.01766](https://arxiv.org/abs/2612.01766))
- **Contribution:** `contributions/2026-12-04_vistok-hw-speedup-lean` (#3888)
- **Verification:** Python `0/0/0` (`66feb7a4ae39df54`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Key verified results:**
  - **Universal Amdahl hardware-transfer latency bound proving even when visual-token compute strictly decreases (`tRed < tFull`), total end-to-end latency remains strictly lower-bounded by fixed hardware overhead `tFix` while still improving (`tFix <= tFix + tRed` and `tFix + tRed < tFix + tFull`) (Lean 4 `2/2`, `0 Classical.choice`):** constructive formalization.
  - **Exact-Q Rational/Integer Audit (Visual-Token Reduction Cross-Hardware Amdahl Latency Bound) (`0/0/0`):** exact arithmetic audit (`66feb7a4ae39df54`).
