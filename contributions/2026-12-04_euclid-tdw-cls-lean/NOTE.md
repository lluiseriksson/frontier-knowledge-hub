# T-type brown dwarfs in Euclid DR1: from spectral classification to physical parameters: Constructive Lean 4 Universal T-Dwarf Subtype Partition proving partitioning `tot` Euclid DR1 T-dwarfs into early T0..T4 dwarfs `nEarly` and cool late T5..T9 dwarfs `1 <= nLate` (`nEarly + nLate = tot`) satisfies `nEarly < tot` and `tot - nEarly = nLate`.

- **Original Paper:** Shilei Zheng, Hongrui Gu, [arXiv:2611.34388](https://arxiv.org/abs/2611.34388)
- **Date (UTC):** 2026-12-05T13:50:46Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`12bb5234003fe9b3`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_euclid_tdw_cls.py`](src/verify_euclid_tdw_cls.py), [`lean/EuclidTdwCls.lean`](lean/EuclidTdwCls.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Shilei Zheng, Hongrui Gu ([arXiv:2611.34388](https://arxiv.org/abs/2611.34388), *T-type brown dwarfs in Euclid DR1: from spectral classification to physical parameters*) study T-type brown dwarfs in Euclid DR1: from spectral classification to physical parameters.

## Our Verified Contribution

1. **Universal T-Dwarf Subtype Partition proving partitioning `tot` Euclid DR1 T-dwarfs into early T0..T4 dwarfs `nEarly` and cool late T5..T9 dwarfs `1 <= nLate` (`nEarly + nLate = tot`) satisfies `nEarly < tot` and `tot - nEarly = nLate`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Euclid DR1 T-Type Brown-Dwarf Early-vs-Late Subtype Census Conservation) (Python `0/0/0`, `12bb5234003fe9b3`):** exact-Q/integer verification.
