# formal-papers-2026: Maximum-Volume Nonnegative Matrix Factorization (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Thanh-Gillis), [github:google-deepmind/formal-papers-2026/2602.04795](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.04795)
- **Date (UTC):** 2026-12-15T19:06:48Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`9e4928836c54e2e0`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_max_volume_nmf.py`](src/verify_gdm_max_volume_nmf.py), [`lean/GdmMaxVolumeNmf.lean`](lean/GdmMaxVolumeNmf.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2602.04795](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2602.04795)) formalizes Thanh and Gillis's maximum-volume nonnegative matrix factorization in Lean 4.

## Our Verified Contribution

1. **Universal Simplex-Volume Identifiability Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q Maximum-Volume NMF Audit (Python `0/0/0`, `9e4928836c54e2e0`):** exact rational/integer audit.
