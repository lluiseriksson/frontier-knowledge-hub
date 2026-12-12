# formal-papers-2026: Matrices with Entries Defined by Products of k-Fibonacci and k-Lucas Numbers (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Fernandez Espinosa-Arciniegas Torres et al.), [github:google-deepmind/formal-papers-2026/2601.12644](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12644)
- **Date (UTC):** 2026-12-12T22:18:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0b49815e044eee2f`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_kfib_klucas_matrices.py`](src/verify_gdm_kfib_klucas_matrices.py), [`lean/GdmKfibKlucasMatrices.lean`](lean/GdmKfibKlucasMatrices.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.12644](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12644)) formalizes Fernandez Espinosa et al.'s spectral and determinant identities for k-Fibonacci/k-Lucas matrices in Lean 4.

## Our Verified Contribution

1. **Universal Binet-Lucas Hankel Rank Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q k-Fibonacci Matrix Audit (Python `0/0/0`, `0b49815e044eee2f`):** exact rational/integer audit.
