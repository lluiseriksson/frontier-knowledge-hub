# formal-papers-2026: Shortest Common Superstring with Reverse Complements (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Yamano-Shibuya), [github:google-deepmind/formal-papers-2026/2601.15814](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.15814)
- **Date (UTC):** 2026-12-13T09:43:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`550d9fe1b071ec62`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_scs_reverse_complements.py`](src/verify_gdm_scs_reverse_complements.py), [`lean/GdmScsReverseComplements.lean`](lean/GdmScsReverseComplements.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.15814](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.15814)) formalizes Yamano and Shibuya's improved approximation ratios for shortest common superstring with reverse complements in Lean 4.

## Our Verified Contribution

1. **Universal Overlap-Cycle Compression Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q SCS Reverse-Complements Audit (Python `0/0/0`, `550d9fe1b071ec62`):** exact rational/integer audit.
