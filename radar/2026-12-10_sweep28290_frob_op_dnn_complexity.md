# Sweep #28290 — A Sample Complexity Bound for Deep Neural Networks with Frobenius and Operator Norm Constraints (`arXiv:2612.08890`, Cycle #3164)

- **Date:** 2026-12-10
- **Paper:** *A Sample Complexity Bound for Deep Neural Networks with Frobenius and Operator Norm Constraints*, `arXiv:2612.08890` (`Machine Learning (cs.LG; stat.ML)`)
- **Contribution:** [#25419 — `contributions/2026-12-10_frob_op_dnn_complexity/NOTE.md`](../contributions/2026-12-10_frob_op_dnn_complexity/NOTE.md)
- **Opportunity ID:** `OPP-2026-12-10-28195` | **Verifier SHA-256:** `1d2fa5c29f63439d06c36c421034ae91dc3459c3bd0ee07766003106be282daa`
- **Verification:** **CLEAN PASS** — `python -W error verify_frob_op_dnn_complexity.py` -> `CHECKS=3`, `OVERALL: ALL PASS`; `lean -DwarningAsError=true FrobOpDnnComplexity.lean` -> `20` theorems, `0` sorry, `ALL_ZERO_BAD`.

## Key Findings & Results Verified
- Verified 3 exact-Q generalization-bound suites confirming >1/2 singular value counting r < 4*||W||_F^2, >= 3/4 orthogonal energy contraction, and cross-layer Frobenius norm sums
- Formalized 20 Init-only Lean 4.36.0 theorems including singular_count_lt_four_frob, trailing_contraction_three_quarters, and frob_cross_layer_term_nonneg (ALL_ZERO_BAD)
