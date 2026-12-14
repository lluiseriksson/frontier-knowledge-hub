# formal-papers-2026: Polynomial-Time Free Flood-It on Co-gem-Free Graphs (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Rosenke-Scheibner), [github:google-deepmind/formal-papers-2026/2602.00690](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.00690)
- **Date (UTC):** 2026-12-14T21:57:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`22f8bcbfa6c0f467`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_flood_it_cogem_free.py`](src/verify_gdm_flood_it_cogem_free.py), [`lean/GdmFloodItCogemFree.lean`](lean/GdmFloodItCogemFree.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.00690](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.00690)) formalizes Rosenke and Scheibner's polynomial-time Free Flood-It algorithm on co-gem-free graphs in Lean 4.

## Our Verified Contribution

1. **Universal Modular-Decomposition Flood Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Free Flood-It Co-gem-Free Audit (Python `0/0/0`, `22f8bcbfa6c0f467`):** exact rational/integer audit.
