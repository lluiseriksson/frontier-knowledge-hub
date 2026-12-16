# formal-papers-2026: Heteroclinic Connections Between Periodic Orbits (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Bridges-Lloyd-Ratliff), [github:google-deepmind/formal-papers-2026/2602.05680](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.05680)
- **Date (UTC):** 2026-12-16T01:46:38Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f34059a5e236c0d8`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_heteroclinic_periodic_orbits.py`](src/verify_gdm_heteroclinic_periodic_orbits.py), [`lean/GdmHeteroclinicPeriodicOrbits.lean`](lean/GdmHeteroclinicPeriodicOrbits.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.05680](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.05680)) formalizes Bridges, Lloyd, and Ratliff's heteroclinic connections between finite-amplitude periodic orbits in Lean 4.

## Our Verified Contribution

1. **Universal Codimension-Two Bifurcation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Heteroclinic Periodic Orbits Audit (Python `0/0/0`, `f34059a5e236c0d8`):** exact rational/integer audit.
