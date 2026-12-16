# formal-papers-2026: Qualitative Graphical Representation of the Describing Function (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Tebaldi-Zanasi), [github:google-deepmind/formal-papers-2026/2602.08435](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.08435)
- **Date (UTC):** 2026-12-16T21:58:12Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8ca727e8e977a641`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_describing_fn_stability.py`](src/verify_gdm_describing_fn_stability.py), [`lean/GdmDescribingFnStability.lean`](lean/GdmDescribingFnStability.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.08435](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.08435)) formalizes Tebaldi and Zanasi's qualitative graphical representation of the describing function in nonlinear systems stability analysis in Lean 4.

## Our Verified Contribution

1. **Universal Describing-Function Nyquist Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Describing Function Stability Audit (Python `0/0/0`, `8ca727e8e977a641`):** exact rational/integer audit.
