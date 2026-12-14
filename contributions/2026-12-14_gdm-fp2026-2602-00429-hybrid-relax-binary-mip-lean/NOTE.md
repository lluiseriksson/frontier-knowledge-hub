# formal-papers-2026: Hybrid Relaxation-Heuristic Framework for Binary MIP (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Wang), [github:google-deepmind/formal-papers-2026/2602.00429](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.00429)
- **Date (UTC):** 2026-12-14T20:18:42Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9cb64794e413a85b`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_hybrid_relax_binary_mip.py`](src/verify_gdm_hybrid_relax_binary_mip.py), [`lean/GdmHybridRelaxBinaryMip.lean`](lean/GdmHybridRelaxBinaryMip.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.00429](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.00429)) formalizes Wang's hybrid relaxation-heuristic framework for solving binary mixed-integer programs in Lean 4.

## Our Verified Contribution

1. **Universal Primal-Dual Binary-MIP Gap Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Hybrid Relaxation Binary MIP Audit (Python `0/0/0`, `9cb64794e413a85b`):** exact rational/integer audit.
