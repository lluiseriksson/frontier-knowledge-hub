# formal-papers-2026: A Wild Steiner-Lehmus Chase (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Grinberg-Orhon), [github:google-deepmind/formal-papers-2026/2601.15591](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.15591)
- **Date (UTC):** 2026-12-13T09:43:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a6a5ebc5025becb5`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_steiner_lehmus_chase.py`](src/verify_gdm_steiner_lehmus_chase.py), [`lean/GdmSteinerLehmusChase.lean`](lean/GdmSteinerLehmusChase.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.15591](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.15591)) formalizes Grinberg and Orhon's Steiner-Lehmus bisector geometry results in Lean 4.

## Our Verified Contribution

1. **Universal Bisector-Symmetry Metric Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Steiner-Lehmus Bisector Audit (Python `0/0/0`, `a6a5ebc5025becb5`):** exact rational/integer audit.
