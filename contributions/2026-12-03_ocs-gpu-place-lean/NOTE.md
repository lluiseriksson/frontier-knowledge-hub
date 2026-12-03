# Optimal GPU Placement for Collective Communication over Reconfigurable Optical Networks: Constructive Lean 4 Universal OCS reconfiguration-latency savings theorem (`T = N * Tsw + Ttx`)

- **Original Paper:** Jiaheng Xiong, Qiaolun Zhang, [arXiv:2612.02749](https://arxiv.org/abs/2612.02749)
- **Date (UTC):** 2026-12-03T22:41:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`b7b1ca9245e2d5b8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_ocs_gpu_place.py`](src/verify_ocs_gpu_place.py), [`lean/OcsGpuPlace.lean`](lean/OcsGpuPlace.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Jiaheng Xiong, Qiaolun Zhang ([arXiv:2612.02749](https://arxiv.org/abs/2612.02749), *Optimal GPU Placement for Collective Communication over Reconfigurable Optical Networks*) study Optimal GPU Placement for Collective Communication over Reconfigurable Optical Networks.

## Our Verified Contribution

1. **Universal OCS reconfiguration-latency savings theorem (`T = N * Tsw + Ttx`) (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (GPU Collective Communication over Reconfigurable Optical Networks: `OCS` Reconfiguration Bound) (Python `0/0/0`, `b7b1ca9245e2d5b8`):** exact-Q/integer verification.
