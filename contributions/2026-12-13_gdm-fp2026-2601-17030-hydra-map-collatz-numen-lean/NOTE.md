# formal-papers-2026: Hydra Map and Numen Formalisms for Collatz Problems (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Maxwell C. Siegel), [github:google-deepmind/formal-papers-2026/2601.17030](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.17030)
- **Date (UTC):** 2026-12-13T16:34:09Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`4c78a7e432cd0cf1`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_hydra_map_collatz_numen.py`](src/verify_gdm_hydra_map_collatz_numen.py), [`lean/GdmHydraMapCollatzNumen.lean`](lean/GdmHydraMapCollatzNumen.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.17030](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.17030)) formalizes Maxwell C. Siegel's Hydra map and Numen formalisms for Collatz-type problems in Lean 4.

## Our Verified Contribution

1. **Universal p-Adic Numen-Orbit Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Hydra-Numen Collatz Audit (Python `0/0/0`, `4c78a7e432cd0cf1`):** exact rational/integer audit.
