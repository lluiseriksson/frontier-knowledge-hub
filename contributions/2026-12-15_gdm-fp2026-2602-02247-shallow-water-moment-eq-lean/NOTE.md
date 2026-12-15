# formal-papers-2026: Energy Equation for Shallow Water Moment Equations (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Koellermeier), [github:google-deepmind/formal-papers-2026/2602.02247](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.02247)
- **Date (UTC):** 2026-12-15T06:22:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`ef976159daa7842c`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_shallow_water_moment_eq.py`](src/verify_gdm_shallow_water_moment_eq.py), [`lean/GdmShallowWaterMomentEq.lean`](lean/GdmShallowWaterMomentEq.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.02247](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.02247)) formalizes Koellermeier's energy equation derivation for shallow water linearized moment equations in Lean 4.

## Our Verified Contribution

1. **Universal Hyperbolic-Moment Energy Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Shallow Water Moment Energy Audit (Python `0/0/0`, `ef976159daa7842c`):** exact rational/integer audit.
