# formal-papers-2026: Low-Rank Strang Splitting for Stiff Matrix ODEs (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Scalone-Guglielmi), [github:google-deepmind/formal-papers-2026/2602.07437](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.07437)
- **Date (UTC):** 2026-12-16T14:21:47Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`410e16323e6893d0`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_lowrank_strang_stiff_ode.py`](src/verify_gdm_lowrank_strang_stiff_ode.py), [`lean/GdmLowrankStrangStiffOde.lean`](lean/GdmLowrankStrangStiffOde.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.07437](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.07437)) formalizes Scalone and Guglielmi's convergence of low-rank Strang splitting for stiff matrix differential equations in Lean 4.

## Our Verified Contribution

1. **Universal Stiff-Splitting Projector-Error Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Low-Rank Strang Splitting Audit (Python `0/0/0`, `410e16323e6893d0`):** exact rational/integer audit.
