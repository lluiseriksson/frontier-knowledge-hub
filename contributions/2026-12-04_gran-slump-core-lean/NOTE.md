# A static-core framework for the slump of an axisymmetric granular column: Constructive Lean 4 Universal Granular-Slump Volume Partition proving partitioning total column volume `tot = core + flow` into static cone `core` and mobilized flow `1 <= flow` yields `core < tot` and exact mobilized volume `tot - core = flow`.

- **Original Paper:** Igor Le Pivert--Jolivet, Cyprien Morize, Alban Sauret et al., [arXiv:2611.41275](https://arxiv.org/abs/2611.41275)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`5dded744e30b027b`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gran_slump_core.py`](src/verify_gran_slump_core.py), [`lean/GranSlumpCore.lean`](lean/GranSlumpCore.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Igor Le Pivert--Jolivet, Cyprien Morize, Alban Sauret et al. ([arXiv:2611.41275](https://arxiv.org/abs/2611.41275), *A static-core framework for the slump of an axisymmetric granular column*) study A static-core framework for the slump of an axisymmetric granular column.

## Our Verified Contribution

1. **Universal Granular-Slump Volume Partition proving partitioning total column volume `tot = core + flow` into static cone `core` and mobilized flow `1 <= flow` yields `core < tot` and exact mobilized volume `tot - core = flow`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Axisymmetric Granular-Column Static-Core Volume Conservation) (Python `0/0/0`, `5dded744e30b027b`):** exact-Q/integer verification.
