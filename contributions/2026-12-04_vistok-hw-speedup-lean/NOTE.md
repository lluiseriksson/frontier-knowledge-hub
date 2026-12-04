# Measured Once: How Far Do Visual-Token Reduction Speedups Travel Across Hardware?: Constructive Lean 4 Universal Amdahl hardware-transfer latency bound proving even when visual-token compute strictly decreases (`tRed < tFull`), total end-to-end latency remains strictly lower-bounded by fixed hardware overhead `tFix` while still improving (`tFix <= tFix + tRed` and `tFix + tRed < tFix + tFull`)

- **Original Paper:** Syed Ahad, Safi Haider Rizvi, Muhammad Rizwan Tahir, Muhammad Mansoor Baig, [arXiv:2612.01766](https://arxiv.org/abs/2612.01766)
- **Date (UTC):** 2026-12-04T09:44:50Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`66feb7a4ae39df54`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_vistok_hw_speedup.py`](src/verify_vistok_hw_speedup.py), [`lean/VistokHwSpeedup.lean`](lean/VistokHwSpeedup.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Syed Ahad, Safi Haider Rizvi, Muhammad Rizwan Tahir, Muhammad Mansoor Baig ([arXiv:2612.01766](https://arxiv.org/abs/2612.01766), *Measured Once: How Far Do Visual-Token Reduction Speedups Travel Across Hardware?*) study Measured Once: How Far Do Visual-Token Reduction Speedups Travel Across Hardware?.

## Our Verified Contribution

1. **Universal Amdahl hardware-transfer latency bound proving even when visual-token compute strictly decreases (`tRed < tFull`), total end-to-end latency remains strictly lower-bounded by fixed hardware overhead `tFix` while still improving (`tFix <= tFix + tRed` and `tFix + tRed < tFix + tFull`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Visual-Token Reduction Cross-Hardware Amdahl Latency Bound) (Python `0/0/0`, `66feb7a4ae39df54`):** exact-Q/integer verification.
