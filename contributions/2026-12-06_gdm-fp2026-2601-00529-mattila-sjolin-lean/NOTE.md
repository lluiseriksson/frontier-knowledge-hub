# formal-papers-2026: Finite-Field Mattila-Sjolin k-Distance Problem (Constructive Lean 4.36.0 Coverage Split)

- **Original Source:** Google DeepMind (formalizing Cheong-Kang-Kim), [github:google-deepmind/formal-papers-2026/2601.00529](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00529)
- **Date (UTC):** 2026-12-06T10:50:40Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`27c7d0caa7f97faa`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_mattila_sjolin_kdist.py`](src/verify_gdm_mattila_sjolin_kdist.py), [`lean/GdmMattilaSjolinKdist.lean`](lean/GdmMattilaSjolinKdist.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.00529](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00529)) formalizes Cheong, Kang, and Kim's Mattila-Sjolin k-distance problem over a finite field in Lean 4.

## Our Verified Contribution

1. **Universal Finite-Field Distance-Tuple Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Finite-Field k-Distance Coverage Audit (Python `0/0/0`, `27c7d0caa7f97faa`):** exact-Q/integer verification.
