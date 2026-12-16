# formal-papers-2026: Computing with Continued Logarithms (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Collins), [github:google-deepmind/formal-papers-2026/2602.07245](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.07245)
- **Date (UTC):** 2026-12-16T11:53:29Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d8b500edb2f8ac00`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_continued_logarithms_comp.py`](src/verify_gdm_continued_logarithms_comp.py), [`lean/GdmContinuedLogarithmsComp.lean`](lean/GdmContinuedLogarithmsComp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.07245](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.07245)) formalizes Collins's computing with continued logarithms in Lean 4.

## Our Verified Contribution

1. **Universal Gosper-Binary-Stream Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Continued Logarithms Audit (Python `0/0/0`, `d8b500edb2f8ac00`):** exact rational/integer audit.
