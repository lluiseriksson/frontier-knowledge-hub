# SALTyRN: An End-to-End Tool for Verified and Optimized Neon-to-RVV Kernel Translation: Constructive Lean 4 Universal RVV VLA Strip-Mining Exact Conservation ((N/vl)*vl + N%vl = N) & Zero-Axiom Verification Pipeline Transitivity

- **Original Paper:** Keagan Chern, Charles Hong, Yakun Sophia Shao, Alvin Cheung, [arXiv:2612.01113](https://arxiv.org/abs/2612.01113)
- **Date (UTC):** 2026-12-03T17:02:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`692d4166521d2017`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_saltyrn_neon_rvv.py`](src/verify_saltyrn_neon_rvv.py), [`lean/SaltyrnNeonRvv.lean`](lean/SaltyrnNeonRvv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Keagan Chern, Charles Hong, Yakun Sophia Shao, Alvin Cheung ([arXiv:2612.01113](https://arxiv.org/abs/2612.01113), *SALTyRN: An End-to-End Tool for Verified and Optimized Neon-to-RVV Kernel Translation*) translate and SMT-verify 35 XNNPack Arm Neon kernels to vector-length-agnostic RISC-V Vector kernels achieving up to 3.3x speedup at VLEN=512.

## Our Verified Contribution

1. **Universal RVV VLA Strip-Mining Exact Conservation ((N/vl)*vl + N%vl = N) & Zero-Axiom Verification Pipeline Transitivity (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact VLEN=128/256/512 Strip-Mining Conservation Audit (Python `0/0/0`, `692d4166521d2017`):** exact-Q/integer verification.
