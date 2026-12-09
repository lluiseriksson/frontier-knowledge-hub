# formal-papers-2026: Bias-Aware BP Decoding of Quantum Codes via Directional Degeneracy (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Mohammad Rowshan), [github:google-deepmind/formal-papers-2026/2601.07240](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.07240)
- **Date (UTC):** 2026-12-09T12:31:52Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`56567327a31ae17f`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_bias_bp_quantum_code.py`](src/verify_gdm_bias_bp_quantum_code.py), [`lean/GdmBiasBpQuantumCode.lean`](lean/GdmBiasBpQuantumCode.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.07240](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.07240)) formalizes Mohammad Rowshan's bias-aware BP quantum code decoding via directional degeneracy in Lean 4.

## Our Verified Contribution

1. **Universal Pauli-Syndrome Degeneracy Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Quantum BP Decoding Audit (Python `0/0/0`, `56567327a31ae17f`):** exact-Q/integer verification.
