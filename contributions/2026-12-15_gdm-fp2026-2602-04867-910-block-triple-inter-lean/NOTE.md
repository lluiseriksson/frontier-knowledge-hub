# formal-papers-2026: Explicit 910-Block Triple Intersection Construction (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Gomes), [github:google-deepmind/formal-papers-2026/2602.04867](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.04867)
- **Date (UTC):** 2026-12-15T19:06:48Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`8208ef20781d4f91`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_910_block_triple_inter.py`](src/verify_gdm_910_block_triple_inter.py), [`lean/Gdm910BlockTripleInter.lean`](lean/Gdm910BlockTripleInter.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.04867](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.04867)) formalizes Gomes's 910-block explicit construction guaranteeing triple intersections with 6-subsets of 60 in Lean 4.

## Our Verified Contribution

1. **Universal Turan-Design Covering Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q 910-Block Triple Intersection Audit (Python `0/0/0`, `8208ef20781d4f91`):** exact rational/integer audit.
