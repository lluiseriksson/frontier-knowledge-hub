# svlang-sdk: A Zero-Dependency Multi-Domain Compiler SDK for Modular VLSI Verification: Constructive Lean 4 Universal Topological-Rank Path Strict Drop, DAG Acyclicity & Zero-Axiom C11 ABI Zero-Leakage Proof

- **Original Paper:** Mayur Kubavat, [arXiv:2612.03431](https://arxiv.org/abs/2612.03431)
- **Date (UTC):** 2026-12-03T17:02:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`227ced7e327b9edd`), Lean 4.36.0 `3/3` (`0 Classical.choice`)
- **Files:** [`src/verify_svlang_acyclic_sdk.py`](src/verify_svlang_acyclic_sdk.py), [`lean/SvlangAcyclicSdk.lean`](lean/SvlangAcyclicSdk.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Mayur Kubavat ([arXiv:2612.03431](https://arxiv.org/abs/2612.03431), *svlang-sdk: A Zero-Dependency Multi-Domain Compiler SDK for Modular VLSI Verification*) architect a 73,892-line 5-layer acyclic C++23/C11 VLSI compiler SDK with 39 frozen C11 ABI symbols and 37.3x faster Arrow export.

## Our Verified Contribution

1. **Universal Topological-Rank Path Strict Drop, DAG Acyclicity & Zero-Axiom C11 ABI Zero-Leakage Proof (Lean 4 `3/3`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact 5-Layer DAG Edge-Rank & 37.3x Speedup Audit (Python `0/0/0`, `227ced7e327b9edd`):** exact-Q/integer verification.
