# A Sample Complexity Bound for Deep Neural Networks with Frobenius and Operator Norm Constraints (`arXiv:2612.08890`)

- **Cycle:** `#3164` | **Contrib:** `#25419` | **Sweep:** `#28290`
- **Opportunity ID:** `OPP-2026-12-10-28195`
- **Domain:** `Machine Learning (cs.LG; stat.ML)`
- **Python Verifier (`-W error`):** [`verify_frob_op_dnn_complexity.py`](./verify_frob_op_dnn_complexity.py) — `CHECKS=3`, `OVERALL: ALL PASS`, `CERT_SHA256=1d2fa5c29f63439d06c36c421034ae91dc3459c3bd0ee07766003106be282daa`
- **Lean 4.36.0 Module:** [`FrobOpDnnComplexity.lean`](./FrobOpDnnComplexity.lean) — `20/20` constructive `Init`-only theorems (`-DwarningAsError=true`, `0` sorry, `BAD_AXIOMS=0` `ALL_ZERO_BAD`)

## Summary
Verifies singular-value count upper bound r < 4*b^2 lem:sampler, trailing singular subspace 3/4 norm contraction, and depth cross-layer Frobenius product sum thm:main/eq:covnum.

- Verified 3 exact-Q generalization-bound suites confirming >1/2 singular value counting r < 4*||W||_F^2, >= 3/4 orthogonal energy contraction, and cross-layer Frobenius norm sums
- Formalized 20 Init-only Lean 4.36.0 theorems including singular_count_lt_four_frob, trailing_contraction_three_quarters, and frob_cross_layer_term_nonneg (ALL_ZERO_BAD)
