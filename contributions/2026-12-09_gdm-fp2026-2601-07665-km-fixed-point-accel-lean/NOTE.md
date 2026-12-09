# formal-papers-2026: Learning to Accelerate Krasnosel'skii-Mann Fixed-Point Iterations (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Martin-Belgioioso), [github:google-deepmind/formal-papers-2026/2601.07665](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.07665)
- **Date (UTC):** 2026-12-09T17:56:17Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`6ab082a9369d70bc`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_km_fixed_point_accel.py`](src/verify_gdm_km_fixed_point_accel.py), [`lean/GdmKmFixedPointAccel.lean`](lean/GdmKmFixedPointAccel.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.07665](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.07665)) formalizes Martin and Belgioioso's guaranteed accelerated Krasnosel'skii-Mann fixed-point scheme in Lean 4.

## Our Verified Contribution

1. **Universal Nonexpansive Operator Relaxation Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Fixed-Point Acceleration Audit (Python `0/0/0`, `6ab082a9369d70bc`):** exact rational/integer audit.
