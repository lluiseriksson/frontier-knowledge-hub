# A two-number rule for spin squeezing in imperfect atom arrays: Constructive Lean 4 Universal Imperfect-Array Filling proving optical-tweezer sites `nTot` divided into loaded spin-squeezed atoms `nFil` and unloaded lattice defects `1 <= nDef` (`nFil + nDef = nTot`) satisfies `nFil < nTot` and `nTot - nFil = nDef`.

- **Original Paper:** Hoang-Long Nguyen, Tuan-Vu Truong, [arXiv:2611.39668](https://arxiv.org/abs/2611.39668)
- **Date (UTC):** 2026-12-05T15:13:18Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`362d2655cdc6bd12`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_atom_sqz_2num.py`](src/verify_atom_sqz_2num.py), [`lean/AtomSqz2num.lean`](lean/AtomSqz2num.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Hoang-Long Nguyen, Tuan-Vu Truong ([arXiv:2611.39668](https://arxiv.org/abs/2611.39668), *A two-number rule for spin squeezing in imperfect atom arrays*) study A two-number rule for spin squeezing in imperfect atom arrays.

## Our Verified Contribution

1. **Universal Imperfect-Array Filling proving optical-tweezer sites `nTot` divided into loaded spin-squeezed atoms `nFil` and unloaded lattice defects `1 <= nDef` (`nFil + nDef = nTot`) satisfies `nFil < nTot` and `nTot - nFil = nDef`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Imperfect Neutral-Atom Array Occupied-Site vs Defect-Vacancy Conservation) (Python `0/0/0`, `362d2655cdc6bd12`):** exact-Q/integer verification.
