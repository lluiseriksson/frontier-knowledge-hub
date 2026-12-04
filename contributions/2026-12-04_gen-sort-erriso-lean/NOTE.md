# Polynomial-Time Generalized Sorting via Compressed Error Isolation: Constructive Lean 4 Universal Error-Isolation Partition Conservation proving isolating `eIso < nCmp` noisy comparisons guarantees at least `1 <= nCmp - eIso` clean order constraints with exact total conservation `(nCmp - eIso) + eIso = nCmp`

- **Original Paper:** Brendan Mumey, [arXiv:2612.06121](https://arxiv.org/abs/2612.06121)
- **Date (UTC):** 2026-12-04T22:26:58Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`05c9f752ff2b233d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_gen_sort_erriso.py`](src/verify_gen_sort_erriso.py), [`lean/GenSortErriso.lean`](lean/GenSortErriso.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Brendan Mumey ([arXiv:2612.06121](https://arxiv.org/abs/2612.06121), *Polynomial-Time Generalized Sorting via Compressed Error Isolation*) study Polynomial-Time Generalized Sorting via Compressed Error Isolation.

## Our Verified Contribution

1. **Universal Error-Isolation Partition Conservation proving isolating `eIso < nCmp` noisy comparisons guarantees at least `1 <= nCmp - eIso` clean order constraints with exact total conservation `(nCmp - eIso) + eIso = nCmp` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Generalized Sorting Compressed Error-Isolation Clean-Comparison Bound) (Python `0/0/0`, `05c9f752ff2b233d`):** exact-Q/integer verification.
