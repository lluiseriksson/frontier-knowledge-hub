# AtlasEdit: From Adaptation Knowledge to Sparse Weight Updates: Constructive Lean 4 Universal Sparse Weight-Update Cardinality Bound proving nonzero frozen weights `nFrozen >= 1` under `nActive + nFrozen = nTotal` guarantees `nActive < nTotal`

- **Original Paper:** Dayong Ren, Piaopiao Yu, [arXiv:2612.00475](https://arxiv.org/abs/2612.00475)
- **Date (UTC):** 2026-12-04T12:06:05Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`1fd3917425abb66d`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_atlasedit_sparse_upd.py`](src/verify_atlasedit_sparse_upd.py), [`lean/AtlaseditSparseUpd.lean`](lean/AtlaseditSparseUpd.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Dayong Ren, Piaopiao Yu ([arXiv:2612.00475](https://arxiv.org/abs/2612.00475), *AtlasEdit: From Adaptation Knowledge to Sparse Weight Updates*) study AtlasEdit: From Adaptation Knowledge to Sparse Weight Updates.

## Our Verified Contribution

1. **Universal Sparse Weight-Update Cardinality Bound proving nonzero frozen weights `nFrozen >= 1` under `nActive + nFrozen = nTotal` guarantees `nActive < nTotal` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (AtlasEdit Sparse Weight Update Parameter Bound) (Python `0/0/0`, `1fd3917425abb66d`):** exact-Q/integer verification.
