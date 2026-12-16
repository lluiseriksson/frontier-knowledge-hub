# formal-papers-2026: Testing Backward-Flatness of Nonlinear Discrete-Time Systems (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Schrotshamer-Kolar-Schoberl), [github:google-deepmind/formal-papers-2026/2602.08385](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.08385)
- **Date (UTC):** 2026-12-16T19:25:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`10ef85fae6ea8731`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_backward_flatness_dt.py`](src/verify_gdm_backward_flatness_dt.py), [`lean/GdmBackwardFlatnessDt.lean`](lean/GdmBackwardFlatnessDt.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.08385](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.08385)) formalizes Schrotshamer, Kolar, and Schoberl's backward-flatness testing for nonlinear discrete-time systems in Lean 4.

## Our Verified Contribution

1. **Universal Discrete-Flatness Distribution Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Backward-Flatness Audit (Python `0/0/0`, `10ef85fae6ea8731`):** exact rational/integer audit.
