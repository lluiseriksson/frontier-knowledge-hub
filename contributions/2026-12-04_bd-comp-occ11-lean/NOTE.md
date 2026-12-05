# Confirmation of 11 brown-dwarf companions to low-mass stars and an estimate of their intrinsic occurrence: Constructive Lean 4 Universal Companion-Survey Partition proving partitioning `tot` monitored low-mass stars into confirmed brown-dwarf hosts `bd` and non-host stars `1 <= rest` (`bd + rest = tot`) yields `bd < tot` and `tot - bd = rest`.

- **Original Paper:** Kamil K. Kalinowski, Simon H. Albrecht, Marcus L. Marcussen et al., [arXiv:2611.41859](https://arxiv.org/abs/2611.41859)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`91233ceb91aef0dd`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_bd_comp_occ11.py`](src/verify_bd_comp_occ11.py), [`lean/BdCompOcc11.lean`](lean/BdCompOcc11.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Kamil K. Kalinowski, Simon H. Albrecht, Marcus L. Marcussen et al. ([arXiv:2611.41859](https://arxiv.org/abs/2611.41859), *Confirmation of 11 brown-dwarf companions to low-mass stars and an estimate of their intrinsic occurrence*) study Confirmation of 11 brown-dwarf companions to low-mass stars and an estimate of their intrinsic occurrence.

## Our Verified Contribution

1. **Universal Companion-Survey Partition proving partitioning `tot` monitored low-mass stars into confirmed brown-dwarf hosts `bd` and non-host stars `1 <= rest` (`bd + rest = tot`) yields `bd < tot` and `tot - bd = rest`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Low-Mass-Star Brown-Dwarf Companion Survey Detection Conservation) (Python `0/0/0`, `91233ceb91aef0dd`):** exact-Q/integer verification.
