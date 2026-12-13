# formal-papers-2026: Non-Hydrodynamic Linear Density-Dependent BGK Solutions (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Florian Kogelbauer), [github:google-deepmind/formal-papers-2026/2601.15259](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.15259)
- **Date (UTC):** 2026-12-13T06:12:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ccbdb5c2170c5b0d`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_nonhydro_bgk_density.py`](src/verify_gdm_nonhydro_bgk_density.py), [`lean/GdmNonhydroBgkDensity.lean`](lean/GdmNonhydroBgkDensity.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.15259](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.15259)) formalizes Florian Kogelbauer's non-hydrodynamic solutions to the linear density-dependent BGK equation in Lean 4.

## Our Verified Contribution

1. **Universal Spectral-Gap Relaxation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Non-Hydrodynamic BGK Audit (Python `0/0/0`, `ccbdb5c2170c5b0d`):** exact rational/integer audit.
