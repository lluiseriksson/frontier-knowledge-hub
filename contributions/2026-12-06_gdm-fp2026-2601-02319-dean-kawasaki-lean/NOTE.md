# formal-papers-2026: Fluctuating Hydrodynamics & Dean-Kawasaki Equation (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Saha-Jangid-de Pirey), [github:google-deepmind/formal-papers-2026/2601.02319](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.02319)
- **Date (UTC):** 2026-12-07T05:22:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ec9366a6588d796a`), Lean 4.36.0 `2/2` (**`1` axiom-free `[]`**, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_dean_kawasaki_hydro.py`](src/verify_gdm_dean_kawasaki_hydro.py), [`lean/GdmDeanKawasakiHydro.lean`](lean/GdmDeanKawasakiHydro.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.02319](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.02319)) formalizes Saha, Jangid, and Arnoulx de Pirey's coarse-graining of stochastic lattice gases and the Dean-Kawasaki equation in Lean 4.

## Our Verified Contribution

1. **Universal Lattice-Gas Large-Deviation Conservation (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Dean-Kawasaki Hydrodynamics Audit (Python `0/0/0`, `ec9366a6588d796a`):** exact-Q/integer verification.
