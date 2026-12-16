# formal-papers-2026: Dynamical Low-Rank Semiclassical Schrodinger Equation (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Liu-Xu-Zhu), [github:google-deepmind/formal-papers-2026/2602.06808](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.06808)
- **Date (UTC):** 2026-12-16T09:24:45Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e8d6f2ed42963cb2`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_dyn_lowrank_schrodinger.py`](src/verify_gdm_dyn_lowrank_schrodinger.py), [`lean/GdmDynLowrankSchrodinger.lean`](lean/GdmDynLowrankSchrodinger.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.06808](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.06808)) formalizes Liu, Xu, and Zhu's dynamical low-rank approximation for the semiclassical Schrodinger equation with uncertainties in Lean 4.

## Our Verified Contribution

1. **Universal Semiclassical-Manifold Projection Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Dynamical Low-Rank Schrodinger Audit (Python `0/0/0`, `e8d6f2ed42963cb2`):** exact rational/integer audit.
