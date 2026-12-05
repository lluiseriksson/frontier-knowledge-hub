# Mixed-Frequency Considerations for Functional VARs: Constructive Lean 4 Universal Mixed-Frequency Observation Gain proving observing `2 <= mSub` high-frequency sub-periods (e.g., `3` months per quarter) over `1 <= tLow` low-frequency periods strictly increases sample count `tLow < mSub * tLow` by exact intra-period observations `(mSub - 1) * tLow`.

- **Original Paper:** Stephanie Ettmeier, Chi Hyun Kim, Frank Schorfheide, [arXiv:2612.05536](https://arxiv.org/abs/2612.05536)
- **Date (UTC):** 2026-12-05T10:15:11Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`29349d66871bc4d8`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_mf_func_var.py`](src/verify_mf_func_var.py), [`lean/MfFuncVar.lean`](lean/MfFuncVar.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Stephanie Ettmeier, Chi Hyun Kim, Frank Schorfheide ([arXiv:2612.05536](https://arxiv.org/abs/2612.05536), *Mixed-Frequency Considerations for Functional VARs*) study Mixed-Frequency Considerations for Functional VARs.

## Our Verified Contribution

1. **Universal Mixed-Frequency Observation Gain proving observing `2 <= mSub` high-frequency sub-periods (e.g., `3` months per quarter) over `1 <= tLow` low-frequency periods strictly increases sample count `tLow < mSub * tLow` by exact intra-period observations `(mSub - 1) * tLow`. (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (Mixed-Frequency Functional VAR High-to-Low Temporal Disaggregation Gain) (Python `0/0/0`, `29349d66871bc4d8`):** exact-Q/integer verification.
