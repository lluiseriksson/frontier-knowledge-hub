# formal-papers-2026: RANDSMAPs Mass-Preserving Neural Decoders (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Patsatzis-Della Pia-Russo), [github:google-deepmind/formal-papers-2026/2601.14794](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.14794)
- **Date (UTC):** 2026-12-13T06:12:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`3de9e26bc86b8d48`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_randsmaps_mass_preserv.py`](src/verify_gdm_randsmaps_mass_preserv.py), [`lean/GdmRandsmapsMassPreserv.lean`](lean/GdmRandsmapsMassPreserv.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.14794](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.14794)) formalizes Patsatzis, Della Pia, and Russo's mass-preserving random-feature neural decoders in Lean 4.

## Our Verified Contribution

1. **Universal Conservation-Law Projection Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q RANDSMAPs Mass-Preservation Audit (Python `0/0/0`, `3de9e26bc86b8d48`):** exact rational/integer audit.
