# formal-papers-2026: Perfect Secret Key Generation for Hypergraphical Sources (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Mukherjee-Chatterjee-Sethi), [github:google-deepmind/formal-papers-2026/2601.10697](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.10697)
- **Date (UTC):** 2026-12-10T10:13:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`78c5327b4548e94c`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_hypergraph_secret_key.py`](src/verify_gdm_hypergraph_secret_key.py), [`lean/GdmHypergraphSecretKey.lean`](lean/GdmHypergraphSecretKey.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.10697](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.10697)) formalizes Mukherjee, Chatterjee, and Sethi's perfect secret key capacity for hypergraphical sources in Lean 4.

## Our Verified Contribution

1. **Universal Minimum-Cut Secrecy Rate Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Hypergraph Secret-Key Audit (Python `0/0/0`, `78c5327b4548e94c`):** exact rational/integer audit.
