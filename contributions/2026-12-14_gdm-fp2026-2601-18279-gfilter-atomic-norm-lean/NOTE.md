# formal-papers-2026: Line Spectral Estimation Using a G-Filter & Atomic Norm (Constructive Lean 4.36.0 Split)

- **Original Source:** Google DeepMind (formalizing Tang-Zhu), [github:google-deepmind/formal-papers-2026/2601.18279](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.18279)
- **Date (UTC):** 2026-12-14T01:29:48Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`d7ac9c717a01d321`), Lean 4.36.0 `2/2` (`1` axiom-free `[]`, `0 Classical.choice`)
- **Files:** [`src/verify_gdm_gfilter_atomic_norm.py`](src/verify_gdm_gfilter_atomic_norm.py), [`lean/GdmGfilterAtomicNorm.lean`](lean/GdmGfilterAtomicNorm.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Work Attribution

Google DeepMind ([formal-papers-2026/2601.18279](https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2601.18279)) formalizes Tang and Zhu's G-filter atomic norm line spectral estimation in Lean 4.

## Our Verified Contribution

1. **Universal G-Filter Atomic-Norm Split (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive formalization.
2. **Exact-Q G-Filter Atomic-Norm Audit (Python `0/0/0`, `d7ac9c717a01d321`):** exact rational/integer audit.
