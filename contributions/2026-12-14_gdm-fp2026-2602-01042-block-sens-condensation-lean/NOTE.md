# formal-papers-2026: Condensation of Block Sensitivity and Certificate Complexity (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Nalli-Polisetty-Sarma), [github:google-deepmind/formal-papers-2026/2602.01042](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.01042)
- **Date (UTC):** 2026-12-14T23:34:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0bdda611cfe75c74`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_block_sens_condensation.py`](src/verify_gdm_block_sens_condensation.py), [`lean/GdmBlockSensCondensation.lean`](lean/GdmBlockSensCondensation.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.01042](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.01042)) formalizes Nalli, Polisetty, and Sarma's condensation of block sensitivity and certificate complexity in Lean 4.

## Our Verified Contribution

1. **Universal Boolean-Certificate Condensation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Block Sensitivity Condensation Audit (Python `0/0/0`, `0bdda611cfe75c74`):** exact rational/integer audit.
