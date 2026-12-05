# Defining fragility for a pre-specified mixed model for repeated measures: a stress test and its operating characteristics: Constructive Lean 4 Universal Fragility-Quotient Boundedness proving a positive fragility index `1 <= fi < nSubj` (minimum subjects flipping statistical significance) leaves `1 <= nSubj - fi ∧ nSubj - fi < nSubj` unperturbed subjects with exact sum `fi + (nSubj - fi) = nSubj`.

- **Original Paper:** Adam J Sullivan, [arXiv:2612.05948](https://arxiv.org/abs/2612.05948)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`2802dcf42634c272`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mmrm_fragility.py`](src/verify_mmrm_fragility.py), [`lean/MmrmFragility.lean`](lean/MmrmFragility.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Adam J Sullivan ([arXiv:2612.05948](https://arxiv.org/abs/2612.05948), *Defining fragility for a pre-specified mixed model for repeated measures: a stress test and its operating characteristics*) study Defining fragility for a pre-specified mixed model for repeated measures: a stress test and its operating characteristics.

## Our Verified Contribution

1. **Universal Fragility-Quotient Boundedness proving a positive fragility index `1 <= fi < nSubj` (minimum subjects flipping statistical significance) leaves `1 <= nSubj - fi ∧ nSubj - fi < nSubj` unperturbed subjects with exact sum `fi + (nSubj - fi) = nSubj`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (MMRM Repeated-Measures Clinical Trial Fragility-Index Quotient Bound) (Python `0/0/0`, `2802dcf42634c272`):** exact-Q/integer verification.
