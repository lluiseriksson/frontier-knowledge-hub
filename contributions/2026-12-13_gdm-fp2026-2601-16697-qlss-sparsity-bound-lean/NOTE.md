# formal-papers-2026: Sparsity-Dependent Complexity Lower Bound of Quantum Linear Solvers (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Mori-Kikuchi-Benedetti), [github:google-deepmind/formal-papers-2026/2601.16697](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.16697)
- **Date (UTC):** 2026-12-13T14:07:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`cb66213ae3664020`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_qlss_sparsity_bound.py`](src/verify_gdm_qlss_sparsity_bound.py), [`lean/GdmQlssSparsityBound.lean`](lean/GdmQlssSparsityBound.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.16697](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.16697)) formalizes Mori, Kikuchi, and Benedetti's sparsity lower bound for quantum linear system solvers in Lean 4.

## Our Verified Contribution

1. **Universal Query-Complexity Sparsity Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q QLSS Sparsity Lower-Bound Audit (Python `0/0/0`, `cb66213ae3664020`):** exact rational/integer audit.
