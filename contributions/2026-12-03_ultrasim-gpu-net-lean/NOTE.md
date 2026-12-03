# UltraSim: Simulating Large-Scale AI Clusters at Packet Level on GPUs: Constructive Lean 4 Universal Lossless Buffer Conservation & Causal Timestamp Monotonicity Across Parallel Steps

- **Original Paper:** Man-Kit Sit, Matej Sandor, Yi-Chieh Wang, Guangming Sheng, Nick Lau et al., [arXiv:2612.00096](https://arxiv.org/abs/2612.00096)
- **Date (UTC):** 2026-12-03T17:03:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2bbd11acc7f3fd9d`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_ultrasim_gpu_net.py`](src/verify_ultrasim_gpu_net.py), [`lean/UltrasimGpuNet.lean`](lean/UltrasimGpuNet.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Man-Kit Sit, Matej Sandor, Yi-Chieh Wang, Guangming Sheng, Nick Lau et al. ([arXiv:2612.00096](https://arxiv.org/abs/2612.00096), *UltraSim: Simulating Large-Scale AI Clusters at Packet Level on GPUs*) build a GPU-accelerated packet-level simulator for large-scale AI clusters preserving lossless PFC flow control and causal event ordering.

## Our Verified Contribution

1. **Universal Lossless Buffer Conservation & Causal Timestamp Monotonicity Across Parallel Steps (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Packet-Level Buffer & Causal Event Ordering Audit (Python `0/0/0`, `2bbd11acc7f3fd9d`):** exact-Q/integer verification.
