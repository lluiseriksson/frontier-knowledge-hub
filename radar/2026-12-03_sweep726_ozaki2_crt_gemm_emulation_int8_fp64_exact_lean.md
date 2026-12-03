# Sweep #726 — Ozaki Scheme II CRT Low-Precision GEMM Emulation (FP64 via INT8/FP4): Constructive Lean 4 Modular Dot-Product Homomorphism, Signed CRT Uniqueness & Zero-Axiom [] 8-Prime INT8 (>2^62) & 4-Bit Bank Kernels (`arXiv:2609.37693`)

- **Date (UTC):** 2026-12-03T07:03:04Z
- **Original author(s):** Pratyai Mazumder, Alexandru Calotoiu & Torsten Hoefler ([arXiv:2609.37693](https://arxiv.org/abs/2609.37693))
- **Contribution:** `contributions/2026-12-03_ozaki2-crt-gemm-emulation-int8-fp64-exact-lean` (#701)
- **Verification:** Python `0/0/0` (`00ec65707cd56ea3`), Lean 4.36.0 `3/3` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Universal Modular GEMM Homomorphism, Signed CRT Uniqueness & Zero-Axiom `[]` >2^62 INT8 Bank Kernel (Lean 4 `3/3`, `1` axiom-free `[]`, `0 Classical.choice`):** proves bit-exact FP64-scale CRT recovery.
  - **Bit-Exact 4x4 (>2^53) INT8 & 3x3 4-Bit CRT GEMM Audit (`0/0/0`):** zero-error reconstruction of all 25 signed matrix-product entries.
