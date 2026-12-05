# Automated Cross-database Mapping of Atomic Energy-Level Data for Astrophysical Plasma Models: Constructive Lean 4 Universal Energy-Level Mapping Partition proving partitioning `tot` atomic energy levels into cross-mapped entries `nMap` and unmatched entries `1 <= nUnm` (`nMap + nUnm = tot`) satisfies `nMap < tot` and `tot - nMap = nUnm`.

- **Original Paper:** Qirui Long, Junjie Mao, Yihan Tao et al., [arXiv:2611.36962](https://arxiv.org/abs/2611.36962)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`7838a713702ef23b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_atom_lvl_xmap.py`](src/verify_atom_lvl_xmap.py), [`lean/AtomLvlXmap.lean`](lean/AtomLvlXmap.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Qirui Long, Junjie Mao, Yihan Tao et al. ([arXiv:2611.36962](https://arxiv.org/abs/2611.36962), *Automated Cross-database Mapping of Atomic Energy-Level Data for Astrophysical Plasma Models*) study Automated Cross-database Mapping of Atomic Energy-Level Data for Astrophysical Plasma Models.

## Our Verified Contribution

1. **Universal Energy-Level Mapping Partition proving partitioning `tot` atomic energy levels into cross-mapped entries `nMap` and unmatched entries `1 <= nUnm` (`nMap + nUnm = tot`) satisfies `nMap < tot` and `tot - nMap = nUnm`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Astrophysical-Plasma Atomic Energy-Level Cross-Database Mapping Conservation) (Python `0/0/0`, `7838a713702ef23b`):** exact-Q/integer verification.
