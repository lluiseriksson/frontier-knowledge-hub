# formal-papers-2026: Lower Bounds for Frank-Wolfe on Strongly Convex Sets (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Halbey-Deza-Zimmer), [github:google-deepmind/formal-papers-2026/2602.04378](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.04378)
- **Date (UTC):** 2026-12-15T16:52:31Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2af0bc2970dd08b3`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_frank_wolfe_strongly_convex.py`](src/verify_gdm_frank_wolfe_strongly_convex.py), [`lean/GdmFrankWolfeStronglyConvex.lean`](lean/GdmFrankWolfeStronglyConvex.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.04378](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.04378)) formalizes Halbey, Deza, and Zimmer's lower bounds for Frank-Wolfe on strongly convex sets in Lean 4.

## Our Verified Contribution

1. **Universal Projection-Free Convergence Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Frank-Wolfe Lower Bounds Audit (Python `0/0/0`, `2af0bc2970dd08b3`):** exact rational/integer audit.
