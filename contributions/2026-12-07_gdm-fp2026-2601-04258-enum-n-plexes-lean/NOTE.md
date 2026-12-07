# formal-papers-2026: Enumeration of n-Plexes (Constructive Lean 4.36.0 Degree Split)

- **Original Source:** Google DeepMind (formalizing Arjun Maniyar), [github:google-deepmind/formal-papers-2026/2601.04258](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.04258)
- **Date (UTC):** 2026-12-07T18:03:37Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1e4985e82d296c63`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_enum_n_plexes.py`](src/verify_gdm_enum_n_plexes.py), [`lean/GdmEnumNPlexes.lean`](lean/GdmEnumNPlexes.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.04258](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.04258)) formalizes Arjun Maniyar's enumeration of n-plexes in Lean 4.

## Our Verified Contribution

1. **Universal Clique-Relaxation Generating Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q n-Plex Degree-Defect Audit (Python `0/0/0`, `1e4985e82d296c63`):** exact-Q/integer verification.
