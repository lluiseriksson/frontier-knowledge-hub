# formal-papers-2026: QuadRank High Throughput Rank (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Koerkamp), [github:google-deepmind/formal-papers-2026/2602.04103](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.04103)
- **Date (UTC):** 2026-12-15T14:44:56Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`0cd05ff9d9b56cb8`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_quadrank_high_throughput.py`](src/verify_gdm_quadrank_high_throughput.py), [`lean/GdmQuadrankHighThroughput.lean`](lean/GdmQuadrankHighThroughput.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.04103](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.04103)) formalizes Koerkamp's QuadRank high-throughput succinct rank structure in Lean 4.

## Our Verified Contribution

1. **Universal Succinct-Bitvector Rank Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q QuadRank Throughput Audit (Python `0/0/0`, `0cd05ff9d9b56cb8`):** exact rational/integer audit.
