# The permutation model for finite missing-data tables: Constructive Lean 4 Universal Missing-Entry Conservation proving positive missing cells `1 <= cMiss` strictly bound observed table entries `cObs < cObs + cMiss` with exact missing-cell count `(cObs + cMiss) - cObs = cMiss`

- **Original Paper:** Amir Saki, Usef Faghihi, [arXiv:2612.04829](https://arxiv.org/abs/2612.04829)
- **Date (UTC):** 2026-12-05T06:45:36Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`12d90fad5e5b4c8f`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_perm_miss_table.py`](src/verify_perm_miss_table.py), [`lean/PermMissTable.lean`](lean/PermMissTable.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Amir Saki, Usef Faghihi ([arXiv:2612.04829](https://arxiv.org/abs/2612.04829), *The permutation model for finite missing-data tables*) study The permutation model for finite missing-data tables.

## Our Verified Contribution

1. **Universal Missing-Entry Conservation proving positive missing cells `1 <= cMiss` strictly bound observed table entries `cObs < cObs + cMiss` with exact missing-cell count `(cObs + cMiss) - cObs = cMiss` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Finite Missing-Data Table Observed-vs-Missing Cell Conservation) (Python `0/0/0`, `12d90fad5e5b4c8f`):** exact-Q/integer verification.
