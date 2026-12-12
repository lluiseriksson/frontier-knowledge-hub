# formal-papers-2026: Explicit Entropic Constructions for Coverage, Facility Location, and Graph Cuts (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Rishabh Iyer), [github:google-deepmind/formal-papers-2026/2601.12724](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12724)
- **Date (UTC):** 2026-12-12T22:18:28Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`a89fe92ffd2e4273`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_entropic_submodular_cuts.py`](src/verify_gdm_entropic_submodular_cuts.py), [`lean/GdmEntropicSubmodularCuts.lean`](lean/GdmEntropicSubmodularCuts.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.12724](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.12724)) formalizes Rishabh Iyer's explicit entropic representations for coverage, facility location, and graph cuts in Lean 4.

## Our Verified Contribution

1. **Universal Shannon-Jensen Cut Polymatroid Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Entropic Submodular Cut Audit (Python `0/0/0`, `a89fe92ffd2e4273`):** exact rational/integer audit.
