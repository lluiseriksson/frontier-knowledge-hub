# formal-papers-2026: Spence's Formula via Dedekind Sum Reciprocity (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Steven Brown), [github:google-deepmind/formal-papers-2026/2601.21034](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.21034)
- **Date (UTC):** 2026-12-14T12:08:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`15cf57ce12cb5cbf`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_spence_dedekind_recip.py`](src/verify_gdm_spence_dedekind_recip.py), [`lean/GdmSpenceDedekindRecip.lean`](lean/GdmSpenceDedekindRecip.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.21034](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.21034)) formalizes Steven Brown's proof of Spence's formula via Dedekind sum reciprocity in Lean 4.

## Our Verified Contribution

1. **Universal Dedekind-Reciprocity Spence Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Spence-Dedekind Reciprocity Audit (Python `0/0/0`, `15cf57ce12cb5cbf`):** exact rational/integer audit.
