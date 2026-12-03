# Sweep #820 — LuWu ZX-Calculus Quantum Compiler: Constructive Lean 4 Double Zero-Axiom [] CNOT/3-CNOT-SWAP, Hadamard Color-Change & CZ Equivalence + Z-Spider Phase-Fusion Associativity (`arXiv:2612.04231`)

- **Date (UTC):** 2026-12-03T09:22:26Z
- **Original author(s):** Tao Zhang, Linghui Chen & Hui Zhai ([arXiv:2612.04231](https://arxiv.org/abs/2612.04231))
- **Contribution:** `contributions/2026-12-03_zx-calculus-quantum-compiler-luwu-rewrites-lean` (#792)
- **Verification:** Python `0/0/0` (`370fb8531a413288`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Key verified results:**
  - **Double Zero-Axiom `[]` ZX-Calculus Rewrite Soundness Kernel (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** proves CNOT involution, 3-CNOT SWAP, Hadamard color-change, and Z-spider fusion.
  - **Exact Scaled-Integer Matrix ZX-Compiler Audit (`0/0/0`):** confirms `(I x H) CNOT (I x H) = 2*CZ` and 16-pair Clifford phase fusion.
