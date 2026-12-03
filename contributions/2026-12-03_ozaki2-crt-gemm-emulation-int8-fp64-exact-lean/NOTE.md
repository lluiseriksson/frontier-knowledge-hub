# Ozaki Scheme II CRT Low-Precision GEMM Emulation (FP64 via INT8/FP4): Constructive Lean 4 Modular Dot-Product Homomorphism, Signed CRT Uniqueness & Zero-Axiom [] 8-Prime INT8 (>2^62) & 4-Bit Bank Kernels

- **Original Paper:** Pratyai Mazumder, Alexandru Calotoiu & Torsten Hoefler, [arXiv:2609.37693](https://arxiv.org/abs/2609.37693)
- **Date (UTC):** 2026-12-03T07:03:04Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`00ec65707cd56ea3`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_ozaki2_crt_gemm_emulation.py`](src/verify_ozaki2_crt_gemm_emulation.py), [`lean/Ozaki2CRTGEMMEmulation.lean`](lean/Ozaki2CRTGEMMEmulation.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Pratyai Mazumder, Alexandru Calotoiu, and Torsten Hoefler ([arXiv:2609.37693](https://arxiv.org/abs/2609.37693), *FP64 Is All You Want, INT8 Is All You Need, FP4/6/8 Is All You Have*) unify Ozaki Scheme II CRT-based emulation of FP64 matrix products using INT8/FP8/FP4 low-precision GEMMs and optimize modulus-bank selection.

## Our Verified Contribution

1. **Universal Modular Dot-Product Homomorphism, Signed CRT Uniqueness & Zero-Axiom `[]` INT8/4-Bit Modulus-Bank Capacity Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** Proves constructively: (a) universal modular 4-element inner-product homomorphism `sum (a_k % m)*(b_k % m) === sum a_k*b_k (mod m)`; (b) universal centered signed CRT uniqueness (`x - y = q*M` and `|x - y| < M => x = y`, guaranteeing zero precision loss); and (c) **ZERO-AXIOM `[]`** pairwise-coprimality & dynamic-range verification of the 8-prime INT8 bank `{251..211}` (`M_8 > 2^{62} > 512 * 2^{53}`) and 4-bit bank `{15, 14, 13, 11}` (`M_4 = 30,030`).
2. **Bit-Exact 4x4 (> 2^53) INT8-CRT GEMM & 3x3 4-Bit-CRT GEMM Reconstruction Audit (Python `0/0/0`):** Reconstructs 16/16 >53-bit signed matrix-product entries from 8 INT8 modular GEMMs with ZERO error, plus 9/9 entries from 4-bit moduli.
