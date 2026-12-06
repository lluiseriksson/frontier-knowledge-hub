# formal-papers-2026: Temporal Two-Grid Scheme for BBM-Burgers Equation (Constructive Lean 4.36.0 Stability Split)

- **Original Source:** Google DeepMind (formalizing Ding-Peng-Wang), [github:google-deepmind/formal-papers-2026/2601.00193](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00193)
- **Date (UTC):** 2026-12-06T08:39:24Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5d0410305d725882`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_bbm_burgers_2grid.py`](src/verify_gdm_bbm_burgers_2grid.py), [`lean/GdmBbmBurgers2grid.lean`](lean/GdmBbmBurgers2grid.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.00193](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.00193)) formalizes Ding, Peng, and Wang's temporal two-grid compact difference scheme for the BBM-Burgers equation in Lean 4.

## Our Verified Contribution

1. **Universal Two-Grid BBM-Burgers Stability Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Coarse-vs-Fine Grid Norm Audit (Python `0/0/0`, `5d0410305d725882`):** exact-Q/integer verification.
