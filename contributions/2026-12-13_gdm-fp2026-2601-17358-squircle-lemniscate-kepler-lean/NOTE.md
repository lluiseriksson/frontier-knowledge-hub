# formal-papers-2026: Squircle-Lemniscate Relation and Keplerian Dynamics (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Fiedorowicz-Ramalingam), [github:google-deepmind/formal-papers-2026/2601.17358](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.17358)
- **Date (UTC):** 2026-12-13T19:10:44Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4c13f40bc7b32df0`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_squircle_lemniscate_kepler.py`](src/verify_gdm_squircle_lemniscate_kepler.py), [`lean/GdmSquircleLemniscateKepler.lean`](lean/GdmSquircleLemniscateKepler.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.17358](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.17358)) formalizes Fiedorowicz and Ramalingam's generalized squircle-lemniscate relation and Keplerian dynamics in Lean 4.

## Our Verified Contribution

1. **Universal Lemniscate-Kepler Area-Law Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Squircle-Lemniscate Kepler Audit (Python `0/0/0`, `4c13f40bc7b32df0`):** exact rational/integer audit.
