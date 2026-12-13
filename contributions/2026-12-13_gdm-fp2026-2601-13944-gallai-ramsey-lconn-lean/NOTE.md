# formal-papers-2026: Gallai-Ramsey Numbers for l-Connected Graphs (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Wang-Zhang et al.), [github:google-deepmind/formal-papers-2026/2601.13944](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.13944)
- **Date (UTC):** 2026-12-13T04:06:20Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3d3d76aa79d26dce`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_gallai_ramsey_lconn.py`](src/verify_gdm_gallai_ramsey_lconn.py), [`lean/GdmGallaiRamseyLconn.lean`](lean/GdmGallaiRamseyLconn.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.13944](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.13944)) formalizes Wang, Zhang et al.'s Gallai-Ramsey bounds for l-connected graphs in Lean 4.

## Our Verified Contribution

1. **Universal Gallai-Partition Rainbow-Free Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Gallai-Ramsey l-Connected Audit (Python `0/0/0`, `3d3d76aa79d26dce`):** exact rational/integer audit.
