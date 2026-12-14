# formal-papers-2026: Zeroth-Order Non-Smooth Submodular-Concave Min-Max (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Farzin-Pun-Braun), [github:google-deepmind/formal-papers-2026/2601.21243](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.21243)
- **Date (UTC):** 2026-12-14T12:08:30Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f6695fd725048c74`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_zeroth_submod_minmax.py`](src/verify_gdm_zeroth_submod_minmax.py), [`lean/GdmZerothSubmodMinmax.lean`](lean/GdmZerothSubmodMinmax.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.21243](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.21243)) formalizes Farzin, Pun, and Braun's zeroth-order non-smooth submodular-concave min-max optimization in Lean 4.

## Our Verified Contribution

1. **Universal Submodular-Concave Saddle Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Zeroth-Order Submodular Min-Max Audit (Python `0/0/0`, `f6695fd725048c74`):** exact rational/integer audit.
