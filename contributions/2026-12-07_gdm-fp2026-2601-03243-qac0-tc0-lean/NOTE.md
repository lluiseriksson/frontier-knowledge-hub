# formal-papers-2026: QAC^0 Contains TC^0 with Many Input Copies (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Grier-Morris-Wu), [github:google-deepmind/formal-papers-2026/2601.03243](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.03243)
- **Date (UTC):** 2026-12-07T11:28:10Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`c50bef0b81759025`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_qac0_contains_tc0.py`](src/verify_gdm_qac0_contains_tc0.py), [`lean/GdmQac0ContainsTc0.lean`](lean/GdmQac0ContainsTc0.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.03243](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.03243)) formalizes Grier, Morris, and Wu's QAC^0 contains TC^0 theorem in Lean 4.

## Our Verified Contribution

1. **Universal Unbounded-Fanout Quantum Gate Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q QAC^0 vs TC^0 Simulation Audit (Python `0/0/0`, `c50bef0b81759025`):** exact-Q/integer verification.
