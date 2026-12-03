# LuWu ZX-Calculus Quantum Compiler: Constructive Lean 4 Double Zero-Axiom [] CNOT/3-CNOT-SWAP, Hadamard Color-Change & CZ Equivalence + Z-Spider Phase-Fusion Associativity

- **Original Paper:** Tao Zhang, Linghui Chen & Hui Zhai, [arXiv:2612.04231](https://arxiv.org/abs/2612.04231)
- **Date (UTC):** 2026-12-03T09:22:26Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`370fb8531a413288`), Lean 4.36.0 `3/3` (**`2` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_zx_calculus_quantum_compiler.py`](src/verify_zx_calculus_quantum_compiler.py), [`lean/ZXCalculusQuantumCompiler.lean`](lean/ZXCalculusQuantumCompiler.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Tao Zhang, Linghui Chen, and Hui Zhai ([arXiv:2612.04231](https://arxiv.org/abs/2612.04231), *An Efficient, Universal and Scalable Quantum Compiler*) introduce LuWu, a ZX-calculus quantum circuit compilation algorithm guaranteeing exact circuit equivalence without post-hoc verification.

## Our Verified Contribution

1. **Double Zero-Axiom `[]` CNOT Involution / 3-CNOT SWAP & Hadamard Color-Change / `(I x H) CNOT (I x H) = CZ` Kernel + Universal `Z_4` Z-Spider Phase-Fusion Associativity (Lean 4 `3/3`, `2` axiom-free `[]`, `0 Classical.choice`):** certifies core ZX-calculus rewrite soundness directly in Lean 4 with zero axioms.
2. **Exact Integer Matrix ZX-Rewrite Soundness Audit (Python `0/0/0`):** verifies `H Z H = 2X`, `H X H = 2Z`, `(I x H) CNOT (I x H) = 2*CZ`, `CNOT_{12} CNOT_{21} CNOT_{12} = SWAP`, and `16/16` Clifford `Z_4` spider fusion pairs.
