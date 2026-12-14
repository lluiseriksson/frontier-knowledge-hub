# formal-papers-2026: Hermitian Indices & Factorization on a Krein Space (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Dritschel-Maestripieri-Rovnyak), [github:google-deepmind/formal-papers-2026/2601.22366](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.22366)
- **Date (UTC):** 2026-12-14T15:25:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`dc6fbd13253c9a5e`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_krein_hermitian_factoriz.py`](src/verify_gdm_krein_hermitian_factoriz.py), [`lean/GdmKreinHermitianFactoriz.lean`](lean/GdmKreinHermitianFactoriz.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.22366](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.22366)) formalizes Dritschel, Maestripieri, and Rovnyak's Hermitian indices and selfadjoint factorization on Krein spaces in Lean 4.

## Our Verified Contribution

1. **Universal Indefinite-Metric Inertia Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Krein-Space Factorization Audit (Python `0/0/0`, `dc6fbd13253c9a5e`):** exact rational/integer audit.
