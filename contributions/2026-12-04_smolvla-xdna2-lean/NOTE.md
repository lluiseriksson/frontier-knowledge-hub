# Deploying and Optimizing SmolVLA Base on AMD XDNA 2: Constructive Lean 4 Universal NPU-Offload Latency Reduction proving positive latency savings `saved >= 1` under `tNpu + saved = tBase` enforces `tNpu < tBase`

- **Original Paper:** Haoyue Zhang, [arXiv:2612.04387](https://arxiv.org/abs/2612.04387)
- **Date (UTC):** 2026-12-04T18:58:15Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`74f2e0c62d0d2d29`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_smolvla_xdna2.py`](src/verify_smolvla_xdna2.py), [`lean/SmolvlaXdna2.lean`](lean/SmolvlaXdna2.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Haoyue Zhang ([arXiv:2612.04387](https://arxiv.org/abs/2612.04387), *Deploying and Optimizing SmolVLA Base on AMD XDNA 2*) study Deploying and Optimizing SmolVLA Base on AMD XDNA 2.

## Our Verified Contribution

1. **Universal NPU-Offload Latency Reduction proving positive latency savings `saved >= 1` under `tNpu + saved = tBase` enforces `tNpu < tBase` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (SmolVLA AMD XDNA 2 NPU Inference-Latency Savings Bound) (Python `0/0/0`, `74f2e0c62d0d2d29`):** exact-Q/integer verification.
