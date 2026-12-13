# formal-papers-2026: Second Order Periodic BVP with Reflection and Piecewise Constant Arguments (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Cabada-Cambeses-Franco), [github:google-deepmind/formal-papers-2026/2601.13291](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.13291)
- **Date (UTC):** 2026-12-13T00:34:57Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`365331a2dfe65b68`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_reflection_periodic_bvp.py`](src/verify_gdm_reflection_periodic_bvp.py), [`lean/GdmReflectionPeriodicBvp.lean`](lean/GdmReflectionPeriodicBvp.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.13291](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.13291)) formalizes Cabada and Cambeses-Franco's Green-function maximum principles for reflection periodic BVPs in Lean 4.

## Our Verified Contribution

1. **Universal Reflected Green-Kernel Positivity Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Reflection Periodic BVP Audit (Python `0/0/0`, `365331a2dfe65b68`):** exact rational/integer audit.
