# CROSS-TRACE: Cost-Sensitive Linkage Auditing for Heterogeneous Security Alerts under Uncertain Evidence: Constructive Lean 4 Universal Cost-Sensitive Audit Risk Monotonicity proving that simultaneously lowering false-positive alerts `fp' <= fp` and missed-linkage false negatives `fn' <= fn` monotonically reduces total weighted audit cost `fp' * cFp + fn' * cFn <= fp * cFp + fn * cFn`

- **Original Paper:** Halil Dursunoglu, Kaan Sulkalar, [arXiv:2612.04900](https://arxiv.org/abs/2612.04900)
- **Date (UTC):** 2026-12-04T18:59:32Z
- **Author (Verification & Contribution):** Lluis Eriksson (`editor@airr.science`)
- **Verification:** Python `0/0/0` (`e5dd738479602843`), Lean 4.36.0 `2/2` (`0 Classical.choice`)
- **Files:** [`src/verify_crosstrace_sec.py`](src/verify_crosstrace_sec.py), [`lean/CrosstraceSec.lean`](lean/CrosstraceSec.lean)
- **License:** MIT (code, Lean proofs, data), CC-BY-4.0 (exposition)

## Original Paper Attribution

Halil Dursunoglu, Kaan Sulkalar ([arXiv:2612.04900](https://arxiv.org/abs/2612.04900), *CROSS-TRACE: Cost-Sensitive Linkage Auditing for Heterogeneous Security Alerts under Uncertain Evidence*) study CROSS-TRACE: Cost-Sensitive Linkage Auditing for Heterogeneous Security Alerts under Uncertain Evidence.

## Our Verified Contribution

1. **Universal Cost-Sensitive Audit Risk Monotonicity proving that simultaneously lowering false-positive alerts `fp' <= fp` and missed-linkage false negatives `fn' <= fn` monotonically reduces total weighted audit cost `fp' * cFp + fn' * cFn <= fp * cFp + fn * cFn` (Lean 4 `2/2`, `0 Classical.choice`, `0 sorry`):** constructive machine-checked proof.
2. **Exact-Q Rational/Integer Audit (CROSS-TRACE Cost-Sensitive Security-Alert Linkage Risk Monotonicity) (Python `0/0/0`, `e5dd738479602843`):** exact-Q/integer verification.
