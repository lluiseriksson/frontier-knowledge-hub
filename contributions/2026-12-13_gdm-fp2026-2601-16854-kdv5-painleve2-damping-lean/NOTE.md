# formal-papers-2026: Fifth-Order KdV Soliton Damping & Painleve II Reduction (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Mahmood-Iqbal-Mumtaz), [github:google-deepmind/formal-papers-2026/2601.16854](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.16854)
- **Date (UTC):** 2026-12-13T14:07:21Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`f32f2d3f1f931edb`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_kdv5_painleve2_damping.py`](src/verify_gdm_kdv5_painleve2_damping.py), [`lean/GdmKdv5Painleve2Damping.lean`](lean/GdmKdv5Painleve2Damping.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.16854](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.16854)) formalizes Mahmood, Iqbal, and Mumtaz's stochastic fifth-order KdV soliton reduction to Painleve II in Lean 4.

## Our Verified Contribution

1. **Universal Similarity-Reduction Soliton Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q KdV5-Painleve-II Damping Audit (Python `0/0/0`, `f32f2d3f1f931edb`):** exact rational/integer audit.
